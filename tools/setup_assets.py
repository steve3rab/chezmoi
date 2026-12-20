#!/usr/bin/env python3
"""Télécharge et vérifie les animations CC0, puis inventorie tous les GLB du studio."""
from __future__ import annotations
import hashlib, json, shutil, struct, sys, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "godot" / "assets"
ANIM_DIR = ASSET_DIR / "animations"
CHAR_DIR = ASSET_DIR / "characters"
URL = "https://github.com/Kinemiq/free-game-animations/releases/download/v1.0/KinemIQ_Free_Animations_CC0_GLB.zip"
SHA256 = "64ca5ab4a92c9da079c5e88ca509391b0a58a24ccf2a1307b16e2f0fc6b23ffc"
ARCHIVE = ROOT / "outputs" / "cache" / "KinemIQ_Free_Animations_CC0_GLB.zip"
MAGIC = 0x46546C67
JSON_CHUNK = 0x4E4F534A

def inspect_glb(path: Path) -> dict:
    with path.open("rb") as f:
        header = f.read(12)
        if len(header) != 12: raise ValueError("en-tête GLB incomplet")
        magic, version, total = struct.unpack("<III", header)
        if magic != MAGIC or version != 2: raise ValueError("GLB 2.0 invalide")
        consumed, doc = 12, None
        while consumed + 8 <= total:
            h = f.read(8)
            if len(h) != 8: break
            size, kind = struct.unpack("<II", h)
            data = f.read(size); consumed += 8 + size
            if len(data) != size: raise ValueError("chunk tronqué")
            if kind == JSON_CHUNK:
                doc = json.loads(data.decode("utf-8").rstrip(" \t\r\n\0")); break
    if doc is None: raise ValueError("chunk JSON absent")
    nodes = doc.get("nodes", [])
    skins = []
    for skin in doc.get("skins", []):
        joints = skin.get("joints", [])
        skins.append({"name": skin.get("name", "skin"), "joint_count": len(joints),
                      "joints": [nodes[i].get("name", f"node_{i}") for i in joints if i < len(nodes)]})
    return {"file": str(path.relative_to(ROOT)), "size_bytes": path.stat().st_size,
            "animations": [a.get("name", f"animation_{i}") for i,a in enumerate(doc.get("animations", []))],
            "animation_count": len(doc.get("animations", [])), "skins": skins,
            "node_count": len(nodes)}

def download_animations() -> int:
    existing = list(ANIM_DIR.rglob("*.glb")) if ANIM_DIR.exists() else []
    if existing and ARCHIVE.is_file() and hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() == SHA256:
        return len(existing)
    if existing:
        shutil.rmtree(ANIM_DIR, ignore_errors=True)
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    print("Téléchargement de la release KinemIQ officielle…", flush=True)
    request = urllib.request.Request(URL, headers={"User-Agent": "Titan-AI-Studio/1.0"})
    with urllib.request.urlopen(request, timeout=90) as response, ARCHIVE.open("wb") as out:
        shutil.copyfileobj(response, out)
    digest = hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()
    if digest != SHA256:
        ARCHIVE.unlink(missing_ok=True)
        raise RuntimeError(f"SHA-256 incorrect : {digest}. Archive supprimée.")
    temp = ARCHIVE.parent / "kinemiq_extract"
    shutil.rmtree(temp, ignore_errors=True); temp.mkdir(parents=True)
    with zipfile.ZipFile(ARCHIVE) as archive:
        for member in archive.infolist():
            target = (temp / member.filename).resolve()
            if temp.resolve() not in target.parents and target != temp.resolve():
                raise RuntimeError("Archive rejetée : chemin de fichier dangereux.")
        archive.extractall(temp)
    files = list(temp.rglob("*.glb"))
    if not files: raise RuntimeError("La release vérifiée ne contient aucun GLB.")
    ANIM_DIR.mkdir(parents=True, exist_ok=True)
    for source in files:
        relative = source.relative_to(temp)
        destination = ANIM_DIR / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    shutil.rmtree(temp, ignore_errors=True)
    return len(files)

def main() -> int:
    count = download_animations()
    files = sorted(ASSET_DIR.rglob("*.glb")) if ASSET_DIR.exists() else []
    report = {"studio": "TITAN AI STUDIO", "animation_library": "KinemIQ Free Animations",
              "license_claim": "CC0-1.0 (verify upstream notice)", "downloaded_animation_glb": count,
              "glb_count": len(files), "assets": [], "characters": {}, "ready_for_character_animation": False, "animation_library_clip_count": 0}
    for path in files:
        try:
            item = inspect_glb(path); report["assets"].append(item)\n            if "/animations/" in path.as_posix().replace("\\\\", "/"):\n                report["animation_library_clip_count"] += item["animation_count"]
            p = path.as_posix().casefold()
            if "virgil_43" in p: report["characters"]["Kairo"] = item
            if "golden_3866" in p: report["characters"]["Varkhan"] = item
        except Exception as exc:
            report.setdefault("errors", []).append({"file": str(path), "error": str(exc)})
    report["characters_have_skeletons"] = all(
        bool(report["characters"].get(k, {}).get("skins")) for k in ("Kairo", "Varkhan"))
    report["ready_for_character_animation"] = report["animation_library_clip_count"] > 0 and report["characters_have_skeletons"]
    output = ASSET_DIR / "asset_manifest.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"animation_glb": count, "all_glb": len(files), "manifest": str(output),
                      "characters_have_embedded_clips": report["ready_for_character_animation"]}, ensure_ascii=False))
    return 0
if __name__ == "__main__":
    try: raise SystemExit(main())
    except Exception as exc:
        print(f"ERREUR préparation des assets : {exc}", file=sys.stderr); raise SystemExit(2)
