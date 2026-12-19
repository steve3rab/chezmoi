# TITAN AI STUDIO — LE CHOC DES TITANS

Atelier local de création et de préparation de l'univers manga *Le Choc des Titans*.

## Démarrage rapide — Windows

1. Installe Python 3.15.3 en 64 bits.
2. Télécharge ou clone ce dépôt.
3. Double-clique sur `launch.bat`.
4. Ouvre http://127.0.0.1:7861.

Guide : [INSTALLATION.md](./INSTALLATION.md). Installation officielle : https://www.python.org/downloads/release/python-3153/.

## Fonctionnalités

- Fiches de référence pour Kaïro et Varkhan.
- Verrouillage de l'identité visuelle, empreinte SHA-256 et prompts négatifs anti-régression.
- Guide de continuité des personnages dans [CHARACTER_CONSISTENCY.md](./CHARACTER_CONSISTENCY.md).
- Création et export de prompts TXT et profils JSON.
- Dossier complet de préproduction de l'épisode 1 : bible de production, scénario dialogué, découpage technique de 20 plans, prompts visuels plan par plan, plan sonore/montage et checklist des éléments.
- Planches graphiques simples de référence via Pillow.
- Envoi facultatif d'un workflow API JSON vers ComfyUI.

## Personnages

**Kaïro — guerrier de la foudre** : cheveux blancs argentés, yeux bleus, manteau samouraï noir/bleu/or, katana, foudre céleste bleue, ultime **Éclair du Néant**.

**Varkhan — roi des flammes** : cheveux rouge sombre, yeux rouges, armure d'obsidienne/cramoisie, flammes rouges, ultime **Annihilation Écarlate**.

## État réel des capacités

L'application prépare les prompts, profils et storyboards. Les planches locales sont des schémas graphiques, pas des illustrations générées par IA. La génération d'images nécessite ComfyUI, un modèle compatible et un workflow API configurés séparément. La génération vidéo n'est pas implémentée.

Avec 8 Go de RAM et un GPU intégré, la génération locale par diffusion sera très limitée.

## Fiabilité et sécurité

- Environnement Python isolé dans `.venv/`.
- Écritures de fichiers atomiques et dossier de sortie ignoré par Git.
- Validation des champs et limitation de taille des workflows.
- Délais réseau explicites et messages d'erreur contrôlés.
- Interface liée par défaut à `127.0.0.1` (non exposée au réseau local).
- Tests unitaires exécutables localement avec `python -m unittest discover -s tests -v`.

Configuration facultative :
- `TITAN_COMFYUI_URL` : URL racine de ComfyUI (défaut `http://127.0.0.1:8188`).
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
