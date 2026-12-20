from __future__ import annotations

"""Pipeline de production TITAN. Les personnages de référence sont les modèles CC0 Virgil #43 et Itzel #5459."""

import os
import re
import shutil
import subprocess
import uuid
from pathlib import Path
from urllib.parse import urlparse

import requests
import gradio as gr

APP_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = APP_DIR / "outputs"
SHOT_PROMPTS = APP_DIR / "VISUAL_PROMPTS_EPISODE_01.md"
REQUEST_TIMEOUT = (10, 180)


def _required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise gr.Error(f"Configuration manquante : ajoute {name} dans les variables d'environnement Windows, puis relance TITAN.")
    return value


def _shot_prompts() -> list[tuple[str, str]]:
    if not SHOT_PROMPTS.is_file():
        raise gr.Error("VISUAL_PROMPTS_EPISODE_01.md est introuvable.")
    content = SHOT_PROMPTS.read_text(encoding="utf-8")
    matches = list(re.finditer(r"(?m)^### (P\d{2}) — ([^\n]+)\n", content))
    shots = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(content)
        prompt = content[match.end():end].strip()
        if match.group(1) == "P20":
            continue  # Le carton final est composé directement au montage.
        if prompt:
            shots.append((match.group(1), prompt))
    if len(shots) < 10:
        raise gr.Error("Les prompts des plans sont incomplets : au moins 10 plans sont requis.")
    return shots


def _download(url: str, target: Path) -> None:
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise gr.Error("Le fournisseur a renvoyé une URL de média non sécurisée.")
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        if len(response.content) > 30 * 1024 * 1024:
            raise gr.Error("Un média dépasse la limite de téléchargement de 30 Mo.")
        target.write_bytes(response.content)
    except requests.RequestException as exc:
        raise gr.Error(f"Échec du téléchargement d'un média : {exc}") from None


def _generate_images(work_dir: Path, prompts: list[tuple[str, str]]) -> list[Path]:
    try:
        import fal_client
    except ImportError:
        raise gr.Error("Le module fal-client manque. Relance launch.bat pour installer les dépendances.") from None
    _required_env("FAL_KEY")
    result_paths = []
    global_style = (
        "Original Japanese 2D anime cinematic film frame, premium hand-drawn animation, "
        "precise clean lineart, expressive faces, detailed fabric and armor, dramatic volumetric lighting, "
        "consistent anatomy, cinematic composition, vertical 9:16. "
        "Kaïro uses the existing Broadside Virgil #43 anime avatar: blue/aqua fade haircut, original anime face and CULTure CULT streetwear T-shirt; add blue-cyan lightning only. "
        "Varkhan uses the existing Broadside Itzel #5459 anime avatar: Skull Devil demon helmet, original hoodie, face covering and spiked shoulder details; add crimson-red fire only. "
        "Do not invent a samurai coat, katana, white hair, obsidian full armor or visible hair under the demon helmet. Preserve left/right geography and never mix character traits. No text, logo or watermark."
    )
    for shot_id, shot_prompt in prompts:
        prompt = f"{global_style} Shot {shot_id}: {shot_prompt}"
        try:
            result = fal_client.subscribe(
                os.getenv("TITAN_FAL_IMAGE_MODEL", "fal-ai/flux/schnell"),
                arguments={"prompt": prompt, "image_size": "portrait_16_9", "num_images": 1, "output_format": "png"},
            )
            images = result.get("images", []) if isinstance(result, dict) else []
            image_url = images[0].get("url") if images and isinstance(images[0], dict) else None
            if not image_url:
                raise RuntimeError("Réponse fal.ai sans URL d'image.")
            image_path = work_dir / f"{shot_id}.png"
            _download(image_url, image_path)
            result_paths.append(image_path)
        except Exception as exc:
            raise gr.Error(f"Génération de {shot_id} impossible : {exc}") from None
    return result_paths


def _generate_voice(work_dir: Path) -> Path:
    api_key = _required_env("ELEVENLABS_API_KEY")
    k_voice = _required_env("TITAN_KAIRO_VOICE_ID")
    v_voice = _required_env("TITAN_VARKHAN_VOICE_ID")
    # Dialogues courts distribués dans l'ordre narratif ; les identités vocales restent distinctes.
    lines = [
        (k_voice, "Tu as ravagé cette cité. Ton règne s'arrête ici, Varkhan."),
        (v_voice, "Tu crois pouvoir me défier ? Je suis le roi des flammes !"),
        (k_voice, "La foudre céleste répond à ton arrogance."),
        (v_voice, "Alors contemple l'Annihilation Écarlate !"),
        (k_voice, "Éclair du Néant !"),
        (v_voice, "Brûle et disparais !"),
    ]
    clips = []
    for index, (voice_id, text) in enumerate(lines, start=1):
        try:
            response = requests.post(
                f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
                params={"output_format": "mp3_44100_128"},
                headers={"xi-api-key": api_key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
                json={"text": text, "model_id": os.getenv("TITAN_ELEVENLABS_MODEL", "eleven_multilingual_v2")},
                timeout=REQUEST_TIMEOUT,
            )
            response.raise_for_status()
            clip = work_dir / f"dialogue_{index:02d}.mp3"
            clip.write_bytes(response.content)
            clips.append(clip)
        except requests.RequestException as exc:
            detail = exc.response.text[:300] if exc.response is not None else str(exc)
            raise gr.Error(f"Génération de la voix {index} impossible : {detail}") from None
    concat_file = work_dir / "audio_list.txt"
    concat_file.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips), encoding="utf-8")
    audio_path = work_dir / "dialogues.mp3"
    _run_ffmpeg(["-f", "concat", "-safe", "0", "-i", str(concat_file), "-c", "copy", str(audio_path)])
    return audio_path


def _find_ffmpeg() -> str | None:
    """Trouve FFmpeg via la configuration, le PATH ou le dossier Téléchargements Windows."""
    configured = os.getenv("TITAN_FFMPEG", "").strip()
    if configured:
        configured_path = Path(configured).expanduser()
        if configured_path.is_file():
            return str(configured_path.resolve())
        found = shutil.which(configured)
        if found:
            return found
        return None

    found = shutil.which("ffmpeg")
    if found:
        return found

    downloads = Path.home() / "Downloads"
    if not downloads.is_dir():
        downloads = Path.home() / "Téléchargements"
    if downloads.is_dir():
        candidates = [downloads / "ffmpeg" / "bin" / "ffmpeg.exe"]
        try:
            candidates.extend(child / "bin" / "ffmpeg.exe" for child in downloads.iterdir() if child.is_dir() and child.name.lower() != "ffmpeg")
        except OSError:
            pass
        for candidate in candidates:
            if candidate.is_file():
                return str(candidate.resolve())
    return None


def _run_ffmpeg(args: list[str]) -> None:
    executable = _find_ffmpeg()
    if not executable:
        raise gr.Error("FFmpeg est introuvable. Vérifie Téléchargements\\ffmpeg\\bin\\ffmpeg.exe ou renseigne TITAN_FFMPEG.")
    try:
        completed = subprocess.run([executable, *args], capture_output=True, text=True, timeout=900, check=False)
    except subprocess.TimeoutExpired:
        raise gr.Error("Le montage vidéo a dépassé le délai maximal de 15 minutes.") from None
    if completed.returncode:
        detail = (completed.stderr or "Erreur FFmpeg inconnue")[-1200:]
        raise gr.Error(f"Le montage vidéo a échoué : {detail}")


def run_full_production():
    """Un clic : génération cloud des images et voix, puis export vidéo MP4."""
    if not _find_ffmpeg():
        raise gr.Error("FFmpeg est introuvable. Place ffmpeg.exe dans Téléchargements\\ffmpeg\\bin ou renseigne TITAN_FFMPEG avec le chemin complet.")
    _required_env("FAL_KEY")
    _required_env("ELEVENLABS_API_KEY")
    prompts = _shot_prompts()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    work_dir = OUTPUT_DIR / f"LE_CHOC_DES_TITANS_{uuid.uuid4().hex[:8]}"
    work_dir.mkdir(parents=True)
    images_dir = work_dir / "images"
    images_dir.mkdir()
    images = _generate_images(images_dir, prompts)
    audio = _generate_voice(work_dir)

    # Diaporama cinématique animé par un léger zoom, puis piste de dialogues.
    concat_file = work_dir / "video_list.txt"
    concat_file.write_text("".join(f"file '{p.as_posix()}'\nduration 4\n" for p in images) + f"file '{images[-1].as_posix()}'\n", encoding="utf-8")
    silent_video = work_dir / "visuals.mp4"
    _run_ffmpeg([
        "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0008,1.08)':d=1:s=1080x1920:fps=24,format=yuv420p",
        "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", str(silent_video),
    ])
    final_video = OUTPUT_DIR / "LE_CHOC_DES_TITANS_EPISODE_01.mp4"
    _run_ffmpeg([
        "-y", "-i", str(silent_video), "-i", str(audio),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
        "-shortest", "-movflags", "+faststart", str(final_video),
    ])
    return str(final_video), (
        f"Épisode assemblé : {len(images)} images générées, 2 voix synthétiques utilisées, "
        "montage MP4 exporté. Les coûts des API dépendent de leur tarification et de la longueur des générations."
    )
