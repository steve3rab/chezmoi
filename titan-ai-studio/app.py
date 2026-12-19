from __future__ import annotations

import json
import os
import re
import uuid
from pathlib import Path

import gradio as gr
import requests
from PIL import Image, ImageDraw, ImageFont

APP_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = APP_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)
COMFY_URL = os.getenv("TITAN_COMFYUI_URL", "http://127.0.0.1:8188").rstrip("/")

CHARACTERS = {
    "Kaïro": {
        "role": "Guerrier de la foudre",
        "age": "24 ans",
        "appearance": "jeune homme athlétique, cheveux blancs argentés en mèches hérissées, yeux bleu électrique, marques lumineuses en forme d'éclair sur les joues, long manteau de samouraï noir avec détails bleus et dorés, katana dans le dos",
        "power": "foudre céleste bleue",
        "ultimate": "Éclair du Néant",
        "palette": ["#101b2c", "#267bd6", "#d9efff"],
    },
    "Varkhan": {
        "role": "Roi des flammes",
        "age": "30 ans",
        "appearance": "guerrier masculin puissant, longs cheveux rouge sombre ébouriffés, yeux rouge incandescent, marques démoniaques discrètes, armure d'obsidienne noire avec accents cramoisis, silhouette imposante",
        "power": "flammes destructrices rouges",
        "ultimate": "Annihilation Écarlate",
        "palette": ["#241015", "#aa2633", "#ffd0a1"],
    },
}

SCENES = [
    ("La confrontation", "Kaïro et Varkhan se font face dans une cité japonaise en ruines, vent violent, poussière et tension avant le duel.", "Les deux guerriers se font face."),
    ("La montée de puissance", "Gros plans alternés sur les yeux de Kaïro et Varkhan, l'électricité bleue et les flammes rouges commencent à entourer leurs corps.", "La foudre et les flammes s'éveillent."),
    ("Le premier échange", "Les deux combattants traversent le champ de bataille à très grande vitesse, échange d'attaques, impacts lumineux et caméra dynamique.", "Le premier échange est dévastateur."),
    ("La transformation", "Varkhan libère sa forme ardente, son aura rouge grandit et les débris se soulèvent autour de lui.", "Varkhan libère sa véritable puissance."),
    ("Les attaques ultimes", "Kaïro déclenche l'Éclair du Néant tandis que Varkhan lance l'Annihilation Écarlate, deux vagues d'énergie se heurtent au centre de l'image.", "Éclair du Néant contre Annihilation Écarlate !"),
    ("Le suspense", "Après l'explosion, silhouettes dans la fumée, Kaïro reste debout face à l'horizon rouge et bleu.", "Ce n'est que le début…"),
]

def safe_name(value: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", value).strip("_") or "titan"

def build_prompt(name: str, style: str, pose: str, extra: str) -> str:
    char = CHARACTERS[name]
    return (
        f"Original Japanese anime character concept art, {char['role']}, {char['age']}. "
        f"{char['appearance']}. Power theme: {char['power']}. "
        f"Pose and expression: {pose}. Art direction: {style}. "
        f"Full body, clean readable silhouette, detailed face, consistent costume design, "
        f"studio anime key visual, strong composition, vertical 9:16. {extra}. "
        "No text, no logo, no watermark, no duplicate limbs, no extra fingers."
    )

def font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except Exception:
            pass
    return ImageFont.load_default()

def make_profile_card(name: str, style: str, pose: str, extra: str):
    char = CHARACTERS[name]
    width, height = 768, 1024
    image = Image.new("RGB", (width, height), char["palette"][0])
    draw = ImageDraw.Draw(image)
    accent, pale = char["palette"][1], char["palette"][2]
    for radius in range(430, 80, -35):
        box = (width - radius, 130 - radius // 3, width + radius, 130 + radius)
        draw.ellipse(box, outline=accent, width=3)
    draw.rectangle((0, 0, width, 16), fill=accent)
    draw.text((48, 48), "TITAN AI STUDIO", font=font(24, True), fill=pale)
    draw.text((48, 112), name.upper(), font=font(66, True), fill="white")
    draw.text((50, 196), char["role"], font=font(30), fill=pale)
    cx = width // 2
    draw.ellipse((cx - 100, 280, cx + 100, 480), fill="#17191e", outline=accent, width=8)
    draw.polygon(
        [(cx - 95, 335), (cx - 125, 265), (cx - 35, 310), (cx + 15, 245),
         (cx + 44, 315), (cx + 120, 270), (cx + 85, 390)],
        fill=accent
    )
    draw.ellipse((cx - 52, 382, cx - 18, 398), fill=pale)
    draw.ellipse((cx + 18, 382, cx + 52, 398), fill=pale)
    draw.polygon(
        [(cx - 115, 505), (cx + 115, 505), (cx + 190, 850), (cx - 190, 850)],
        fill="#12151b", outline=accent
    )
    draw.line((cx, 510, cx, 850), fill=accent, width=12)
    draw.text((48, 890), f"POUVOIR : {char['power']}", font=font(23, True), fill=pale)
    draw.text((48, 930), f"ULTIME : {char['ultimate']}", font=font(22), fill="white")
    draw.text((48, 978), "PLANCHE DE RÉFÉRENCE — À PERSONNALISER", font=font(14, True), fill="#c6cbd2")
    out = OUTPUT_DIR / f"{safe_name(name)}_reference_{uuid.uuid4().hex[:8]}.png"
    image.save(out)
    prompt_path = out.with_suffix(".txt")
    prompt_path.write_text(build_prompt(name, style, pose, extra), encoding="utf-8")
    return str(out), str(prompt_path), build_prompt(name, style, pose, extra)

def save_character_json(name: str, style: str, pose: str, extra: str):
    data = {
        "name": name, **CHARACTERS[name], "style": style, "pose": pose, "extra_prompt": extra,
        "positive_prompt": build_prompt(name, style, pose, extra),
        "negative_prompt": "text, watermark, logo, low quality, blurry face, inconsistent costume, extra limbs, extra fingers, deformed hands",
        "aspect_ratio": "9:16",
    }
    out = OUTPUT_DIR / f"{safe_name(name)}_profile_{uuid.uuid4().hex[:8]}.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(out)

def check_comfyui():
    try:
        response = requests.get(f"{COMFY_URL}/system_stats", timeout=3)
        response.raise_for_status()
        info = response.json()
        devices = info.get("devices", [])
        names = [d.get("name", "GPU") for d in devices if isinstance(d, dict)]
        suffix = ", ".join(names) if names else "serveur accessible"
        return f"ComfyUI est joignable ({suffix}). Le modèle et le workflow doivent être installés/configurés séparément."
    except Exception as exc:
        return f"ComfyUI non détecté sur {COMFY_URL}. Le mode local intégré reste disponible. Détail : {exc}"

def submit_comfyui_workflow(workflow_json: str):
    if not workflow_json.strip():
        raise gr.Error("Colle d'abord un workflow ComfyUI au format API JSON.")
    try:
        workflow = json.loads(workflow_json)
    except json.JSONDecodeError as exc:
        raise gr.Error(f"JSON invalide : {exc}") from exc
    try:
        response = requests.post(
            f"{COMFY_URL}/prompt",
            json={"prompt": workflow, "client_id": str(uuid.uuid4())},
            timeout=10,
        )
        response.raise_for_status()
        payload = response.json()
        return f"Tâche envoyée à ComfyUI. Prompt ID : {payload.get('prompt_id', 'inconnu')}"
    except requests.RequestException as exc:
        raise gr.Error(f"Impossible d'envoyer le workflow. Vérifie ComfyUI sur {COMFY_URL}. Détail : {exc}") from exc

def create_storyboard():
    lines = []
    for index, (title, description, caption) in enumerate(SCENES, start=1):
        lines.append(f"SCÈNE {index} — {title}\nVisuel : {description}\nTexte écran : {caption}")
    text = "\n\n".join(lines)
    path = OUTPUT_DIR / f"storyboard_{uuid.uuid4().hex[:8]}.txt"
    path.write_text(text, encoding="utf-8")
    return text, str(path)

with gr.Blocks(title="TITAN AI STUDIO", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # ⚡ TITAN AI STUDIO
        ### Atelier manga — personnages, références et storyboard vertical
        **Mode léger pour PC Windows avec 8 Go de RAM et carte graphique intégrée.**

        Les fiches graphiques intégrées sont des planches de repère typographiques, pas des illustrations IA.
        Pour une véritable génération d'images, connecte un moteur local comme ComfyUI avec un modèle installé séparément.
        """
    )
    with gr.Tab("Personnages"):
        with gr.Row():
            with gr.Column():
                character = gr.Dropdown(list(CHARACTERS.keys()), value="Kaïro", label="Personnage")
                art_style = gr.Textbox(label="Direction artistique", value="anime japonais 2D cinématique, fantasy sombre, encrage précis, éclairage dramatique, palette contrastée")
                pose = gr.Textbox(label="Pose / expression", value="pose héroïque de trois-quarts, regard déterminé")
                extra = gr.Textbox(label="Détails supplémentaires", value="décor minimal, silhouette lisible", lines=2)
                generate = gr.Button("Créer la fiche de référence", variant="primary")
            with gr.Column():
                reference_image = gr.Image(label="Planche de référence locale", type="filepath")
                prompt_out = gr.Textbox(label="Prompt prêt à utiliser dans un modèle IA", lines=8)
                prompt_file = gr.File(label="Prompt TXT")
                profile_file = gr.File(label="Profil personnage JSON")

        def generate_character(name, style, pose_text, extra_text):
            image_path, text_path, prompt = make_profile_card(name, style, pose_text, extra_text)
            json_path = save_character_json(name, style, pose_text, extra_text)
            return image_path, prompt, text_path, json_path

        generate.click(generate_character, inputs=[character, art_style, pose, extra], outputs=[reference_image, prompt_out, prompt_file, profile_file])

    with gr.Tab("Storyboard"):
        gr.Markdown("## Le Choc des Titans — Épisode 1 : La naissance du chaos")
        storyboard_text = gr.Textbox(lines=20, label="Storyboard")
        storyboard_file = gr.File(label="Storyboard TXT")
        storyboard_button = gr.Button("Préparer les 6 scènes")
        storyboard_button.click(create_storyboard, outputs=[storyboard_text, storyboard_file])

    with gr.Tab("Génération locale ComfyUI"):
        gr.Markdown(
            """
            ## Connecter ton moteur d'images local
            1. Installe ComfyUI séparément.
            2. Télécharge un checkpoint adapté et vérifie sa licence.
            3. Démarre ComfyUI sur le port 8188.
            4. Dans ComfyUI, exporte le workflow au format API et colle son JSON ici.

            Avec un GPU intégré et 8 Go de RAM, les gros modèles de diffusion risquent d'être trop gourmands.
            Commence par un modèle léger, une petite résolution et une seule image.
            """
        )
        status = gr.Textbox(label="État du moteur", interactive=False)
        check_button = gr.Button("Vérifier ComfyUI")
        check_button.click(check_comfyui, outputs=status)
        workflow_json = gr.Code(label="Workflow ComfyUI — API JSON", language="json", lines=18)
        send_button = gr.Button("Envoyer le workflow", variant="primary")
        send_button.click(submit_comfyui_workflow, inputs=workflow_json, outputs=status)

    with gr.Tab("Aide / capacité du PC"):
        gr.Markdown(
            """
            ### Ce que ton ordinateur peut raisonnablement faire
            - Préparer les prompts, profils et storyboards : oui.
            - Composer des images existantes en vidéo verticale : oui, avec l'outil de montage de la première version.
            - Générer des images avec un modèle IA lourd localement : probablement trop lent ou insuffisant avec 8 Go de RAM et GPU intégré.
            - Générer des vidéos de combat IA localement : non recommandé sur cette configuration.

            Aucun abonnement ni clé API n'est requis pour les fonctions intégrées.
            """
        )
    gr.Markdown("TITAN AI STUDIO · Prototype local · Les fichiers créés sont enregistrés dans le sous-dossier outputs.")

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7861)
