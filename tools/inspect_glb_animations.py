#!/usr/bin/env python3
"""Inspecte les chunks JSON des GLB et produit un inventaire d'animations/squelettes.

Aucune dépendance externe. Usage:
  python tools/inspect_glb_animations.py
  python tools/inspect_glb_animations.py --root godot/assets/animations --output godot/assets/animations/manifest.json
"""
from __future__ import annotations
import argparse
import json
import struct
from pathlib import Path

GLB_MAGIC = 0x46546C67
JSON_CHUNK = 0x4E4F534A

def inspect(path: Path) -> dict:
    with path.open("rb") as stream:
        header = stream.read(12)
        if len(header) != 12:
            raise ValueError("en-tête GLB incomplet")
        magic, version, total_length = struct.unpack("<III", header)
        if magic != GLB_MAGIC:
            raise ValueError("signature GLB invalide")
        if version != 2:
            raise ValueError(f"version GLB non prise en charge: {version}")
        json_data = None
        consumed = 12
        while consumed + 8 <= total_length:
            chunk_header = stream.read(8)
            if len(chunk_header) != 8:
                break
            chunk_length, chunk_type = struct.unpack("<II", chunk_header)
            chunk = stream.read(chunk_length)
            consumed += 8 + chunk_length
            if len(chunk) != chunk_length:
                raise ValueError("chunk tronqué")
            if chunk_type == JSON_CHUNK:
                json_data = json.loads(chunk.decode("utf-8").rstrip(" \t\r\n\0"))
                break
        if json_data is None:
            raise ValueError("chunk JSON absent")
    nodes = json_data.get("nodes", [])
    skins = json_data.get("skins", [])
    animations = json_data.get("animations", [])
    skin_info = []
    for skin in skins:
        joints = skin.get("joints", [])
        skin_info.append({
            "name": skin.get("name", "skin"),
            "joint_count": len(joints),
            "joints": [nodes[index].get("name", f"node_{index}") for index in joints if index < len(nodes)],
        })
    return {
        "file": path.name,
        "size_bytes": path.stat().st_size,
        "animation_count": len(animations),
        "animations": [item.get("name", f"animation_{i}") for i, item in enumerate(animations)],
        "skins": skin_info,
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("godot/assets/animations"))
    parser.add_argument("--output", type=Path, default=Path("godot/assets/animations/manifest.json"))
    args = parser.parse_args()
    files = sorted(args.root.rglob("*.glb")) if args.root.exists() else []
    report = {"asset_root": str(args.root), "glb_count": len(files), "files": [], "errors": []}
    for path in files:
        try:
            report["files"].append(inspect(path))
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            report["errors"].append({"file": str(path), "error": str(exc)})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(report['files'])} GLB analysé(s), {len(report['errors'])} erreur(s). Rapport : {args.output}")
    return 1 if report["errors"] else 0

if __name__ == "__main__":
    raise SystemExit(main())
