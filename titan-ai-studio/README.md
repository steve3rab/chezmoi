# TITAN AI STUDIO — application locale

Application Python de bureau/web locale pour préparer l'univers manga **LE CHOC DES TITANS**.

## Fonctions disponibles
- Fiches de référence pour Kaïro et Varkhan.
- Création et export de prompts en texte.
- Export des profils de personnages en JSON.
- Préparation d'un storyboard de six scènes.
- Cartes de référence graphiques simples générées localement avec Pillow.
- Vérification de la disponibilité de ComfyUI et envoi d'un workflow API JSON fourni par l'utilisateur.

## Installation rapide (Windows)

1. Installe Python 3.11 ou 3.12 64 bits depuis https://www.python.org/downloads/windows/.
2. Ouvre ce dossier dans l'Explorateur Windows.
3. Double-clique sur `launch.bat`.
4. Ouvre l'adresse locale indiquée dans le terminal (par défaut http://127.0.0.1:7861).

Si le lanceur ne trouve pas Python, réinstalle Python en cochant **Add Python to PATH**, puis ferme et rouvre le terminal.

## Installation manuelle

Dans CMD, depuis ce dossier :

```bat
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

## Génération IA : ce qui est réellement inclus

Cette version ne contient pas de modèle de diffusion et ne génère pas encore d'illustrations neuronales de façon autonome. Les visuels intégrés sont des cartes de référence simples. Pour une génération IA réelle, installer et démarrer ComfyUI séparément, ajouter un checkpoint compatible, puis fournir un workflow au format API dans l'application.

Un ordinateur avec 8 Go de RAM et un GPU intégré n'est pas adapté aux gros modèles de diffusion et encore moins à la génération vidéo locale. Les performances peuvent être très faibles ou insuffisantes.

Voir [INSTALLATION.md](./INSTALLATION.md) pour les détails.
