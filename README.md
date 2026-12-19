# TITAN AI STUDIO — LE CHOC DES TITANS

Atelier local de création et de préparation de l'univers manga *Le Choc des Titans*.

## Démarrage rapide — Windows

1. Installe Python 3.15.3 en 64 bits.
2. Télécharge ou clone ce dépôt.
3. Double-clique sur `launch.bat`.
4. Ouvre http://127.0.0.1:7861.

Guide : [INSTALLATION.md](./INSTALLATION.md). Installation officielle : https://www.python.org/downloads/release/python-3153/.

## Fonctionnalités

- Un seul bouton orchestre la production cloud de l'épisode.
- Génération des images des plans par fal.ai (modèle configurable).
- Génération de deux voix distinctes par ElevenLabs (identifiants de voix configurables).
- Assemblage automatique d'un MP4 vertical avec zooms, images et dialogues via FFmpeg.
- Scénario, découpage, prompts et continuité des personnages conservés dans le dépôt.

## Personnages

**Kaïro — guerrier de la foudre** : cheveux blancs argentés, yeux bleus, manteau samouraï noir/bleu/or, katana, foudre céleste bleue, ultime **Éclair du Néant**.

**Varkhan — roi des flammes** : cheveux rouge sombre, yeux rouges, armure d'obsidienne/cramoisie, flammes rouges, ultime **Annihilation Écarlate**.

## État réel des capacités

La production utilise des services cloud et ne dépend pas de la puissance du GPU local. L'export actuel fabrique un montage MP4 à partir des images fixes générées, avec un léger mouvement de caméra et les dialogues audio. Il ne génère pas encore de véritables séquences animées image-par-image ni de musique originale. Les appels aux API sont payants selon les tarifs et quotas de chaque fournisseur.

Prérequis de production : une clé fal.ai, une clé ElevenLabs, un identifiant de voix pour Kaïro, un identifiant de voix pour Varkhan et FFmpeg installé localement. Voir la section Configuration cloud dans INSTALLATION.md.

## Fiabilité et sécurité

- Environnement Python isolé dans `.venv/`.
- Écritures de fichiers atomiques et dossier de sortie ignoré par Git.
- Validation des champs et limitation de taille des workflows.
- Délais réseau explicites et messages d'erreur contrôlés.
- Interface liée par défaut à `127.0.0.1` (non exposée au réseau local).
- Tests unitaires exécutables localement avec `python -m unittest discover -s tests -v`.

Configuration facultative :
- `FAL_KEY` : clé API fal.ai.
- `TITAN_FAL_IMAGE_MODEL` : modèle image (défaut `fal-ai/flux/schnell`).
- `ELEVENLABS_API_KEY` : clé API ElevenLabs.
- `TITAN_KAIRO_VOICE_ID` et `TITAN_VARKHAN_VOICE_ID` : identifiants des deux voix.
- `TITAN_ELEVENLABS_MODEL` : modèle vocal (défaut `eleven_multilingual_v2`).
- `TITAN_FFMPEG` : exécutable FFmpeg (défaut `ffmpeg`).
- `TITAN_HOST` : adresse d'écoute de l'interface (défaut `127.0.0.1`).
- `TITAN_PORT` : port de l'interface (défaut `7861`).
- `TITAN_LOG_LEVEL` : niveau de journalisation (défaut `INFO`).

## Structure

```text
.
├── tests/test_app.py
├── app.py
├── launch.bat
├── requirements.txt
├── README.md
├── INSTALLATION.md
└── CHARACTER_CONSISTENCY.md
```

Les fichiers générés sont stockés dans `outputs/`, qui n'est pas versionné.

---
*TITAN AI STUDIO — Imagine. Crée. Fais entrer les titans dans l'arène.*
