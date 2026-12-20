from __future__ import annotations

"""Orchestrateur local TITAN : assets vérifiés, Godot, puis FFmpeg."""

import json
import os
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

import gradio as gr

APP_DIR = Path(__file__).resolve().parent
GODOT_DIR = APP_DIR / "godot"
OUTPUT_DIR = APP_DIR / "outputs"
KAIRO_MODEL = GODOT_DIR / "assets" / "characters" / "Kairo" / "Virgil_43.glb"
VARKHAN_MODEL = GODOT_DIR / "assets" / "characters" / "Varkhan" / "Golden_3866.glb"
DOWNLOAD_ROOTS = [Path.home() / "Téléchargements" / "anime" / "glb", Path.home() / "Downloads" / "anime" / "glb"]


def _find_executable(env_name: str, names: tuple[str, ...], extra_paths: list[Path]) -> str | None:
    configured = os.getenv(env_name, "").strip()
    if configured:
        path = Path(configured).expanduser()
        if path.is_file():
            return str(path.resolve())
        return shutil.which(configured)
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    for path in extra_paths:
        if path.is_file():
            return str(path.resolve())
    return None


def _find_ffmpeg() -> str | None:
    roots = [Path.home() / "Téléchargements", Path.home() / "Downloads"]
    candidates = [root / "ffmpeg" / "bin" / "ffmpeg.exe" for root in roots]
    for root in roots:
        if root.is_dir():
            candidates.extend(child / "bin" / "ffmpeg.exe" for child in root.iterdir() if child.is_dir())
    return _find_executable("TITAN_FFMPEG", ("ffmpeg", "ffmpeg.exe"), candidates)


def _find_godot() -> str | None:
    roots = [Path.home() / "Téléchargements", Path.home() / "Downloads"]
    candidates = []
    for root in roots:
        candidates.extend([root / "Godot.exe", root / "Godot" / "Godot.exe"])
        for pattern in ("Godot_v4*.exe", "Godot*.exe"):
            candidates.extend(root.glob(pattern))
            candidates.extend((root / "Godot").glob(pattern))
    program_files = Path(os.getenv("ProgramFiles", r"C:\\Program Files"))
    candidates.extend([program_files / "Godot" / "Godot_v4.exe", program_files / "Godot" / "Godot.exe"])
    return _find_executable("TITAN_GODOT", ("godot", "godot4", "Godot.exe"), candidates)


def _run(command: list[str], label: str, timeout: int) -> subprocess.CompletedProcess:
    try:
        result = subprocess.run(command, cwd=APP_DIR, capture_output=True, text=True,
                                timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        raise gr.Error(f"{label} a dépassé le délai maximal.") from None
    if result.returncode:
        detail = (result.stderr or result.stdout or "Erreur inconnue")[-3500:]
        raise gr.Error(f"{label} a échoué : {detail}")
    return result


def _install_character_models() -> None:
    targets = [(KAIRO_MODEL, ("virgil", "43")), (VARKHAN_MODEL, ("golden", "3866"))]
    source_dir = next((p for p in DOWNLOAD_ROOTS if p.is_dir()), None)
    for destination, tokens in targets:
        if destination.is_file():
            continue
        candidates = [p for p in source_dir.glob("*.glb")
                      if all(token in p.stem.casefold() for token in tokens)] if source_dir else []
        if len(candidates) == 1:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(candidates[0], destination)


def _prepare_assets() -> dict:
    python = sys.executable
    _run([python, str(APP_DIR / "tools" / "setup_assets.py")],
         "Préparation et vérification des ressources 3D", 900)
    manifest_path = GODOT_DIR / "assets" / "asset_manifest.json"
    if not manifest_path.is_file():
        raise gr.Error("Le manifeste des ressources n'a pas été créé.")
    return json.loads(manifest_path.read_text(encoding="utf-8"))


def run_full_production():
    """Un clic : prépare les ressources, contrôle les rigs et refuse tout faux rendu."""
    _install_character_models()
    missing = [p.name for p in (KAIRO_MODEL, VARKHAN_MODEL) if not p.is_file()]
    if missing:
        raise gr.Error(
            "Modèles 3D absents : " + ", ".join(missing)
            + ". Place Virgil_43.glb et Golden_3866.glb dans Téléchargements/anime/glb."
        )
    godot = _find_godot()
    if not godot:
        raise gr.Error("Godot 4 est introuvable. Vérifie Téléchargements/Godot ou TITAN_GODOT.")
    ffmpeg = _find_ffmpeg()
    if not ffmpeg:
        raise gr.Error("FFmpeg est introuvable. Vérifie Téléchargements/ffmpeg/bin/ffmpeg.exe.")
    manifest = _prepare_assets()
    _run([godot, "--headless", "--path", str(GODOT_DIR), "--import"],
         "Importation des ressources dans Godot", 600)

    characters = manifest.get("characters", {})
    summary = []
    for key, label in (("Kairo", "Virgil #43 / Kaïro"), ("Varkhan", "Golden #3866 / Varkhan")):
        info = characters.get(key, {})
        count = info.get("animation_count", 0)
        names = ", ".join(info.get("animations", [])[:8]) or "aucun clip intégré"
        summary.append(f"{label} : {count} animation(s) ({names})")
    if not manifest.get("ready_for_character_animation", False):
        raise gr.Error(
            "Ressources téléchargées et inventoriées, mais les avatars n'ont pas tous d'animation intégrée. "
            "Les clips KinemIQ sont sur un rig distinct et le retargeting n'est pas encore validé. "
            "Le studio bloque volontairement l'export plutôt que de produire une vidéo où seule la caméra bouge. "
            + " | ".join(summary)
            + " — Rapport : godot/assets/asset_manifest.json. "
            "Prochaine étape technique : construire et valider les BoneMap Godot à partir de ces rigs."
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    job = OUTPUT_DIR / ("LE_CHOC_DES_TITANS_" + uuid.uuid4().hex[:8])
    frames = job / "frames"
    frames.mkdir(parents=True)
    _run([godot, "--path", str(GODOT_DIR), "--script", "res://render_episode.gd",
          "--", "--output", str(frames), "--seconds-per-shot", "3"],
         "Rendu 3D Godot", 1800)
    if not any(frames.glob("frame_*.png")):
        raise gr.Error("Godot n'a produit aucune image : export annulé.")
    video = OUTPUT_DIR / "LE_CHOC_DES_TITANS_EPISODE_01.mp4"
    _run([ffmpeg, "-y", "-framerate", "24", "-i", str(frames / "frame_%05d.png"),
          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "20",
          "-movflags", "+faststart", str(video)], "Encodage MP4 FFmpeg", 1800)
    return str(video), "Épisode exporté. Les clips présents dans les deux avatars ont été détectés avant le rendu."
