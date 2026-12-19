from __future__ import annotations

import json
import hashlib
import logging
import os
import re
import tempfile
import unicodedata
import uuid
from pathlib import Path
from urllib.parse import urlsplit

import gradio as gr
import requests
from PIL import Image, ImageDraw, ImageFont

APP_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = APP_DIR / "outputs"
DEFAULT_COMFY_URL = "http://127.0.0.1:8188"
MAX_TEXT_LENGTH = 4_000
MAX_WORKFLOW_BYTES = 2_000_000
REQUEST_TIMEOUT = (3.05, 20)
LOG = logging.getLogger("titan_ai_studio")

CHARACTERS = {
    "Kaïro": {
        "role": "Guerrier de la foudre", "age": "24 ans",
        "appearance": "jeune homme athlétique, cheveux blancs argentés en mèches hérissées, yeux bleu électrique, marques lumineuses en forme d'éclair sur les joues, long manteau de samouraï noir avec détails bleus et dorés, katana dans le dos",
        "power": "foudre céleste bleue", "ultimate": "Éclair du Néant",
        "palette": ["#101b2c", "#267bd6", "#d9efff"],
    },
    "Varkhan": {
        "role": "Roi des flammes", "age": "30 ans",
        "appearance": "guerrier masculin puissant, longs cheveux rouge sombre ébouriffés, yeux rouge incandescent, marques démoniaques discrètes, armure d'obsidienne noire avec accents cramoisis, silhouette imposante",
        "power": "flammes destructrices rouges", "ultimate": "Annihilation Écarlate",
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


def comfy_url() -> str:
    value = os.getenv("TITAN_COMFYUI_URL", DEFAULT_COMFY_URL).strip().rstrip("/")
    parsed = urlsplit(value)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("TITAN_COMFYUI_URL doit être une URL HTTP(S) valide.")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("L'URL ComfyUI ne doit contenir ni identifiants, ni paramètres, ni fragment.")
    if parsed.path not in {"", "/"}:
        raise ValueError("L'URL ComfyUI doit désigner la racine du serveur, sans chemin.")
    return value


def ensure_output_dir() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return OUTPUT_DIR


def safe_name(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", str(value))
    ascii_name = normalized.encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "_", ascii_name).strip("_")
    return cleaned[:60] or "titan"


def validate_text(value: str, label: str, *, required: bool = False) -> str:
    value = (value or "").strip()
    if required and not value:
        raise gr.Error(f"Le champ « {label} » est obligatoire.")
    if len(value) > MAX_TEXT_LENGTH:
        raise gr.Error(f"Le champ « {label} » dépasse {MAX_TEXT_LENGTH} caractères.")
    return value


def atomic_write(path: Path, content: str) -> None:
    ensure_output_dir()
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="\n", dir=path.parent, delete=False) as handle:
            temp_name = handle.name
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_name, path)
    except OSError:
        if temp_name:
            try:
                os.unlink(temp_name)
            except OSError:
                pass
        LOG.exception("Échec d'écriture du fichier %s", path.name)
        raise gr.Error("Impossible d'enregistrer le fichier. Vérifie les droits et l'espace disque.") from None



def canonical_fingerprint(name: str) -> str:
    """Empreinte stable des attributs visuels canoniques du personnage."""
    if name not in CHARACTERS:
        raise gr.Error("Personnage inconnu.")
    canonical = {key: CHARACTERS[name][key] for key in ("role", "age", "appearance", "power", "ultimate", "palette")}
    payload = json.dumps(canonical, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def character_lock_text(name: str) -> str:
    if name not in CHARACTERS:
        raise gr.Error("Personnage inconnu.")
    char = CHARACTERS[name]
    return (f"IDENTITÉ VERROUILLÉE — {name}\nRôle : {char['role']}\nApparence canonique : {char['appearance']}\n"
            f"Pouvoir : {char['power']}\nAttaque ultime : {char['ultimate']}\n"
            f"Empreinte canonique : {canonical_fingerprint(name)[:16]}")


def build_negative_prompt(name: str) -> str:
    if name not in CHARACTERS:
        raise gr.Error("Personnage inconnu.")
    common = "different character, changed face, changed hairstyle, changed hair color, changed eye color, changed costume, missing signature accessories, inconsistent proportions, alternate outfit, text, watermark, logo, low quality, blurry face, extra limbs, extra fingers, deformed hands"
    if name == "Kaïro":
        return common + ", red hair, red eyes, red fire aura, obsidian armor"
    return common + ", silver hair, white hair, blue eyes, blue lightning aura, samurai coat"


def build_prompt(name: str, style: str, pose: str, extra: str) -> str:
    if name not in CHARACTERS:
        raise gr.Error("Personnage inconnu. Choisis Kaïro ou Varkhan.")
    char = CHARACTERS[name]
    style = validate_text(style, "Direction artistique", required=True)
    pose = validate_text(pose, "Pose / expression", required=True)
    extra = validate_text(extra, "Détails supplémentaires")
    return (
        f"Original Japanese anime character concept art, {char['role']}, {char['age']}. "
        f"{char['appearance']}. Power theme: {char['power']}. "
        f"CHARACTER CONTINUITY LOCK: preserve this exact established identity in every image: face, hairstyle, hair color, eye color, body proportions, signature costume, accessories and color palette. Do not redesign, reinterpret, age-shift or swap traits. "
        f"Pose and expression: {pose}. Art direction: {style}. "
        f"Full body, clean readable silhouette, detailed face, consistent costume design, "
        f"studio anime key visual, strong composition, vertical 9:16. {extra}. "
        "No text, no logo, no watermark, no duplicate limbs, no extra fingers."
    )


def load_font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default()


def make_profile_card(name: str, style: str, pose: str, extra: str):
    if name not in CHARACTERS:
        raise gr.Error("Personnage inconnu.")
    prompt = build_prompt(name, style, pose, extra)
    char = CHARACTERS[name]
    width, height = 768, 1024
    image = Image.new("RGB", (width, height), char["palette"][0])
    draw = ImageDraw.Draw(image)
    accent, pale = char["palette"][1], char["palette"][2]
    for radius in range(430, 80, -35):
        draw.ellipse((width-radius, 130-radius//3, width+radius, 130+radius), outline=accent, width=3)
    draw.rectangle((0, 0, width, 16), fill=accent)
    draw.text((48, 48), "TITAN AI STUDIO", font=load_font(24, True), fill=pale)
    draw.text((48, 112), name.upper(), font=load_font(66, True), fill="white")
    draw.text((50, 196), char["role"], font=load_font(30), fill=pale)
    cx = width // 2
    draw.ellipse((cx-100, 280, cx+100, 480), fill="#17191e", outline=accent, width=8)
    draw.polygon([(cx-95,335),(cx-125,265),(cx-35,310),(cx+15,245),(cx+44,315),(cx+120,270),(cx+85,390)], fill=accent)
    draw.ellipse((cx-52,382,cx-18,398), fill=pale)
    draw.ellipse((cx+18,382,cx+52,398), fill=pale)
    draw.polygon([(cx-115,505),(cx+115,505),(cx+190,850),(cx-190,850)], fill="#12151b", outline=accent)
    draw.line((cx,510,cx,850), fill=accent, width=12)
    draw.text((48,890), f"POUVOIR : {char['power']}", font=load_font(23, True), fill=pale)
    draw.text((48,930), f"ULTIME : {char['ultimate']}", font=load_font(22), fill="white")
    draw.text((48,978), "PLANCHE DE RÉFÉRENCE — À PERSONNALISER", font=load_font(14, True), fill="#c6cbd2")
    output = ensure_output_dir()
    image_path = output / f"{safe_name(name)}_reference_{uuid.uuid4().hex[:8]}.png"
    prompt_path = image_path.with_suffix(".txt")
    try:
        image.save(image_path, format="PNG", optimize=True)
    except OSError:
        LOG.exception("Échec de création de la planche")
        raise gr.Error("Impossible de créer l'image de référence.") from None
    atomic_write(prompt_path, prompt)
    return str(image_path), str(prompt_path), prompt


def save_character_json(name: str, style: str, pose: str, extra: str):
    prompt = build_prompt(name, style, pose, extra)
    data = {
        "schema_version": 1, "name": name, **CHARACTERS[name],
        "style": validate_text(style, "Direction artistique", required=True),
        "pose": validate_text(pose, "Pose / expression", required=True),
        "extra_prompt": validate_text(extra, "Détails supplémentaires"),
        "positive_prompt": prompt,
        "negative_prompt": build_negative_prompt(name),
        "character_lock": {"enabled": True, "version": 1, "fingerprint_sha256": canonical_fingerprint(name), "canonical_identity": character_lock_text(name)},
        "aspect_ratio": "9:16",
    }
    path = ensure_output_dir() / f"{safe_name(name)}_profile_{uuid.uuid4().hex[:8]}.json"
    atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    return str(path)


def configured_port() -> int:
    raw = os.getenv("TITAN_PORT", "7861").strip()
    try:
        port = int(raw)
    except ValueError as exc:
        raise ValueError("TITAN_PORT doit être un nombre entre 1 et 65535.") from exc
    if not 1 <= port <= 65535:
        raise ValueError("TITAN_PORT doit être compris entre 1 et 65535.")
    return port


def check_comfyui():
    try:
        response = requests.get(f"{comfy_url()}/system_stats", timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        info = response.json()
        devices = info.get("devices", []) if isinstance(info, dict) else []
        names = [d.get("name", "GPU") for d in devices if isinstance(d, dict)]
        suffix = ", ".join(names) if names else "serveur accessible"
        return f"ComfyUI est joignable ({suffix}). Le modèle et le workflow restent à configurer."
    except (requests.RequestException, ValueError) as exc:
        LOG.warning("ComfyUI indisponible: %s", exc)
        return f"ComfyUI non détecté ou configuration invalide. Vérifie TITAN_COMFYUI_URL (actuellement : {os.getenv('TITAN_COMFYUI_URL', DEFAULT_COMFY_URL)})."


def submit_comfyui_workflow(workflow_json: str):
    raw = (workflow_json or "").strip()
    if not raw:
        raise gr.Error("Colle d'abord un workflow ComfyUI au format API JSON.")
    if len(raw.encode("utf-8")) > MAX_WORKFLOW_BYTES:
        raise gr.Error("Le workflow dépasse la taille maximale autorisée (2 Mo).")
    try:
        workflow = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise gr.Error(f"JSON invalide à la ligne {exc.lineno}, colonne {exc.colno}.") from exc
    if not isinstance(workflow, dict) or not workflow:
        raise gr.Error("Le workflow doit être un objet JSON non vide au format API ComfyUI.")
    try:
        response = requests.post(
            f"{comfy_url()}/prompt",
            json={"prompt": workflow, "client_id": str(uuid.uuid4())},
            timeout=REQUEST_TIMEOUT,
        )
        if not response.ok:
            detail = response.text[:500].replace("\n", " ")
            raise gr.Error(f"ComfyUI a refusé le workflow (HTTP {response.status_code}) : {detail}")
        try:
            payload = response.json()
        except ValueError as exc:
            raise gr.Error("ComfyUI a renvoyé une réponse qui n'est pas un JSON valide.") from exc
        prompt_id = payload.get("prompt_id") if isinstance(payload, dict) else None
        if not prompt_id:
            raise gr.Error("ComfyUI a répondu, mais aucun prompt_id n'a été retourné.")
        return f"Tâche envoyée à ComfyUI. Prompt ID : {prompt_id}"
    except requests.Timeout as exc:
        raise gr.Error("ComfyUI ne répond pas dans le délai prévu. Vérifie le serveur et réessaie.") from exc
    except requests.RequestException as exc:
        LOG.warning("Échec de l'envoi à ComfyUI: %s", exc)
        raise gr.Error("Impossible de joindre ComfyUI. Vérifie son démarrage et son URL.") from None


def create_storyboard():
    text = "\n\n".join(
        f"SCÈNE {i} — {title}\nVisuel : {description}\nTexte écran : {caption}"
        for i, (title, description, caption) in enumerate(SCENES, start=1)
    )
    path = ensure_output_dir() / f"storyboard_{uuid.uuid4().hex[:8]}.txt"
    atomic_write(path, text + "\n")
    return text, str(path)


def generate_character(name, style, pose, extra):
    image_path, text_path, prompt = make_profile_card(name, style, pose, extra)
    json_path = save_character_json(name, style, pose, extra)
    return image_path, prompt, text_path, json_path


def build_ui():
    with gr.Blocks(title="TITAN AI STUDIO", theme=gr.themes.Soft()) as demo:
        gr.Markdown(
            "# ⚡ TITAN AI STUDIO\n### Atelier manga — personnages, références et storyboard vertical\n"
            "Mode léger pour préparer ton univers. Les planches intégrées sont des schémas graphiques, pas des images IA."
        )
        with gr.Tab("Personnages"):
            with gr.Row():
                with gr.Column():
                    character = gr.Dropdown(list(CHARACTERS), value="Kaïro", label="Personnage")
                    lock_preview = gr.Textbox(label="Bible du personnage — identité verrouillée", value=character_lock_text("Kaïro"), lines=5, interactive=False)
                    negative_preview = gr.Textbox(label="Prompt négatif anti-régression", value=build_negative_prompt("Kaïro"), lines=3, interactive=False)
                    character.change(lambda name: (character_lock_text(name), build_negative_prompt(name)), inputs=character, outputs=[lock_preview, negative_preview])
                    art_style = gr.Textbox(label="Direction artistique", value="anime japonais 2D cinématique, fantasy sombre, encrage précis, éclairage dramatique, palette contrastée")
                    pose = gr.Textbox(label="Pose / expression", value="pose héroïque de trois-quarts, regard déterminé")
                    extra = gr.Textbox(label="Détails supplémentaires", value="décor minimal, silhouette lisible", lines=2)
                    generate = gr.Button("Créer la fiche de référence", variant="primary")
                with gr.Column():
                    reference_image = gr.Image(label="Planche de référence locale", type="filepath")
                    prompt_out = gr.Textbox(label="Prompt positif avec identité verrouillée", lines=10)
                    gr.Markdown("Le verrouillage renforce la cohérence des prompts, mais ne garantit pas une identité pixel-identique : utilise aussi la même image de référence, le même modèle et une graine fixe dans ton moteur IA.")
                    prompt_file = gr.File(label="Prompt TXT")
                    profile_file = gr.File(label="Profil personnage JSON")
            generate.click(generate_character, [character, art_style, pose, extra], [reference_image, prompt_out, prompt_file, profile_file])
        with gr.Tab("Storyboard"):
            gr.Markdown("## Le Choc des Titans — Épisode 1 : La naissance du chaos")
            storyboard_text = gr.Textbox(lines=20, label="Storyboard")
            storyboard_file = gr.File(label="Storyboard TXT")
            gr.Button("Préparer les 6 scènes").click(create_storyboard, outputs=[storyboard_text, storyboard_file])
        with gr.Tab("Génération locale ComfyUI"):
            gr.Markdown(
                "Installe ComfyUI séparément, télécharge un modèle compatible et exporte un workflow au format API JSON. "
                "Par défaut, TITAN AI STUDIO cherche ComfyUI sur http://127.0.0.1:8188. "
                "L'URL peut être changée avec la variable d'environnement TITAN_COMFYUI_URL."
            )
            status = gr.Textbox(label="État du moteur", interactive=False)
            gr.Button("Vérifier ComfyUI").click(check_comfyui, outputs=status)
            workflow_json = gr.Code(label="Workflow ComfyUI — API JSON", language="json", lines=18)
            gr.Button("Envoyer le workflow", variant="primary").click(submit_comfyui_workflow, inputs=workflow_json, outputs=status)
        with gr.Tab("Aide / capacité du PC"):
            gr.Markdown(
                "### Capacités actuelles\n"
                "- Préparer prompts, profils et storyboards : oui.\n"
                "- Créer des planches graphiques simples : oui.\n"
                "- Générer de vraies images IA : via ComfyUI installé et configuré séparément.\n"
                "- Générer des vidéos : non implémenté dans cette version.\n\n"
                "Avec 8 Go de RAM et un GPU intégré, les modèles de diffusion seront généralement très lents ou impossibles à exécuter."
            )
        gr.Markdown("TITAN AI STUDIO · Prototype local · Fichiers enregistrés dans outputs/.")
    return demo


if __name__ == "__main__":
    logging.basicConfig(level=os.getenv("TITAN_LOG_LEVEL", "INFO").upper(), format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    ensure_output_dir()
    app = build_ui()
    app.queue(max_size=16).launch(
        server_name=os.getenv("TITAN_HOST", "127.0.0.1"),
        server_port=configured_port(),
        show_error=False,
    )
