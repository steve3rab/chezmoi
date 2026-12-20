from __future__ import annotations

"""Production locale de TITAN : scènes 3D Godot existantes + assemblage FFmpeg."""

import os
import shutil
import subprocess
import uuid
from pathlib import Path

import gradio as gr

APP_DIR = Path(__file__).resolve().parent
GODOT_DIR = APP_DIR / "godot"
OUTPUT_DIR = APP_DIR / "outputs"
KAIRO_MODEL = GODOT_DIR / "assets" / "characters" / "Kairo" / "Virgil_43.glb"
VARKHAN_MODEL = GODOT_DIR / "assets" / "characters" / "Varkhan" / "Golden_3866.glb"
DOWNLOADS_ANIME_GLB = Path.home() / "Downloads" / "anime" / "glb"


def _find_executable(env_name: str, names: tuple[str, ...], extra_paths: list[Path]) -> str | None:
    configured = os.getenv(env_name, "").strip()
    if configured:
        path = Path(configured).expanduser()
        if path.is_file():
            return str(path.resolve())
        found = shutil.which(configured)
        if found:
            return found
        return None
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    for path in extra_paths:
        if path.is_file():
            return str(path.resolve())
    return None


def _find_ffmpeg() -> str | None:
    downloads = Path.home() / "Downloads"
    if not downloads.is_dir():
        downloads = Path.home() / "Téléchargements"
    candidates = [downloads / "ffmpeg" / "bin" / "ffmpeg.exe"]
    if downloads.is_dir():
        try:
            candidates.extend(child / "bin" / "ffmpeg.exe" for child in downloads.iterdir() if child.is_dir())
        except OSError:
            pass
    return _find_executable("TITAN_FFMPEG", ("ffmpeg", "ffmpeg.exe"), candidates)


def _find_godot() -> str | None:
    program_files = Path(os.getenv("ProgramFiles", r"C:\Program Files"))
    local = Path(os.getenv("LOCALAPPDATA", str(Path.home() / "AppData" / "Local")))
    download_roots = [Path.home() / "Téléchargements", Path.home() / "Downloads"]
    candidates = [
        program_files / "Godot" / "Godot_v4.exe",
        program_files / "Godot" / "Godot.exe",
        local / "Programs" / "Godot" / "Godot.exe",
    ]
    for downloads in download_roots:
        candidates.extend([
            downloads / "Godot.exe",
            downloads / "Godot" / "Godot.exe",
        ])
        for pattern in ("Godot_v4*.exe", "Godot*.exe"):
            candidates.extend(downloads.glob(pattern))
            candidates.extend((downloads / "Godot").glob(pattern))
    return _find_executable("TITAN_GODOT", ("godot", "godot4", "Godot_v4.exe", "Godot.exe"), candidates)


def _run(command: list[str], label: str, timeout: int) -> None:
    try:
        result = subprocess.run(command, cwd=APP_DIR, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        raise gr.Error(f"{label} a dépassé le délai maximal.") from None
    if result.returncode:
        detail = (result.stderr or result.stdout or "Erreur inconnue")[-2500:]
        raise gr.Error(f"{label} a échoué : {detail}")


def _install_downloaded_character_models() -> None:
    """Copie les GLB déjà présents dans Téléchargements/anime/glb vers les chemins Godot."""
    source_dir = DOWNLOADS_ANIME_GLB
    if not source_dir.is_dir():
        french_dir = Path.home() / "Téléchargements" / "anime" / "glb"
        if french_dir.is_dir():
            source_dir = french_dir
    targets = [
        (KAIRO_MODEL, ("virgil", "43")),
        (VARKHAN_MODEL, ("golden", "3866")),
    ]
    for destination, tokens in targets:
        if destination.is_file():
            continue
        candidates = [
            path for path in source_dir.glob("*.glb")
            if all(token in path.stem.casefold() for token in tokens)
        ] if source_dir.is_dir() else []
        if len(candidates) == 1:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(candidates[0], destination)


def run_full_production():
    """Un clic : rend les scènes avec les assets locaux, puis encode le MP4."""
    _install_downloaded_character_models()
    missing = [str(path.relative_to(APP_DIR)) for path in (KAIRO_MODEL, VARKHAN_MODEL) if not path.is_file()]
    if missing:
        raise gr.Error(
            "Modèles 3D manquants : " + ", ".join(missing)
            + ". Place les fichiers Virgil_43.glb et Golden_3866.glb dans Téléchargements/anime/glb, puis relance."
        )
    godot = _find_godot()
    if not godot:
        raise gr.Error("Godot 4 est introuvable. Installe-le depuis https://godotengine.org/download/windows/ ou définis TITAN_GODOT.")
    ffmpeg = _find_ffmpeg()
    if not ffmpeg:
        raise gr.Error("FFmpeg est introuvable. TITAN cherche aussi dans Téléchargements\\ffmpeg\\bin\\ffmpeg.exe.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    job = OUTPUT_DIR / f"LE_CHOC_DES_TITANS_{uuid.uuid4().hex[:8]}"
    frames = job / "frames"
    frames.mkdir(parents=True)
    # Godot importe d'abord les ressources GLB dans son cache .godot.
    _run([godot, "--headless", "--path", str(GODOT_DIR), "--import"], "Importation des ressources Godot", 600)
    _run([
        godot, "--path", str(GODOT_DIR), "--script", "res://render_episode.gd",
        "--", "--output", str(frames), "--seconds-per-shot", "3"
    ], "Rendu des scènes 3D Godot", 1800)

    frame_pattern = str(frames / "frame_%05d.png")
    video = OUTPUT_DIR / "LE_CHOC_DES_TITANS_EPISODE_01.mp4"
    audio_candidates = []
    audio_dir = GODOT_DIR / "assets" / "audio"
    if audio_dir.is_dir():
        audio_candidates = sorted(p for p in audio_dir.iterdir() if p.suffix.lower() in {".wav", ".ogg", ".mp3", ".m4a"})
    command = [ffmpeg, "-y", "-framerate", "24", "-i", frame_pattern]
    if audio_candidates:
        command += ["-stream_loop", "-1", "-i", str(audio_candidates[0])]
    command += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "20"]
    if audio_candidates:
        command += ["-c:a", "aac", "-shortest"]
    else:
        command += ["-an"]
    command += ["-movflags", "+faststart", str(video)]
    _run(command, "Encodage MP4 FFmpeg", 1800)
    audio_note = " Une piste audio locale a été ajoutée." if audio_candidates else " Aucune piste audio locale trouvée : vidéo exportée sans son."
    return str(video), (
        "Épisode rendu à partir des modèles 3D et animations disponibles localement, puis encodé en MP4."
        + audio_note + " Les animations externes KinemIQ ne sont pas encore retargetées automatiquement."
    )
