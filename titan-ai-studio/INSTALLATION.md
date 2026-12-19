# Installer TITAN AI STUDIO sous Windows

Ce guide concerne l'application Python locale située dans `titan-ai-studio/`. Le site web principal est le fichier [index.html](../index.html) à la racine du dépôt.

## Prérequis

- Windows 10 ou Windows 11.
- Python 3.11 ou 3.12 en version 64 bits.
- Connexion Internet lors de la première installation pour télécharger les bibliothèques.
- 8 Go de RAM suffisent pour l'interface et les outils légers, mais pas pour garantir une génération d'images IA locale.

## Installation en un clic

1. Télécharge le dépôt GitHub ou clone-le.
2. Ouvre le dossier `titan-ai-studio`.
3. Double-clique sur `launch.bat`.
4. Le script crée l'environnement Python, installe les dépendances et démarre l'application.
5. Ouvre l'adresse affichée dans le terminal (par défaut `http://127.0.0.1:7861`).

## Installation manuelle

Ouvre CMD dans le dossier `titan-ai-studio`, puis exécute :

```bat
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Si `py` n'est pas reconnu, installe Python depuis https://www.python.org/downloads/windows/ et coche **Add Python to PATH**. Ferme puis rouvre CMD.

## Fonctions disponibles

- Fiches Kaïro et Varkhan.
- Prompts et profils JSON exportables.
- Storyboard de six scènes.
- Cartes graphiques simples de référence.
- Connexion facultative à ComfyUI et envoi d'un workflow API JSON fourni.

## Génération d'images et de vidéos : limites

L'application ne contient pas de modèle IA et ne réalise pas encore de génération text-to-image autonome. Les cartes produites localement sont des schémas graphiques de référence, pas des illustrations de diffusion.

Pour générer de vraies images, il faut installer ComfyUI séparément, télécharger un modèle compatible et configurer un workflow API. L'application peut alors transmettre ce workflow à ComfyUI lorsqu'il est lancé sur `http://127.0.0.1:8188`.

La génération vidéo n'est pas implémentée dans cette version. Avec 8 Go de RAM et un GPU intégré, les modèles de diffusion seront généralement très lents ou impossibles à exécuter. Ne pas s'attendre à produire des vidéos IA localement sur cette configuration.

## Dépannage

- **Python introuvable :** réinstaller Python 3.11/3.12 en activant l'option PATH.
- **Port déjà utilisé :** fermer l'autre application qui utilise le port ou modifier la configuration Gradio dans `app.py`.
- **ComfyUI hors ligne :** vérifier qu'il est démarré et accessible sur `http://127.0.0.1:8188`.
- **Erreur de workflow :** vérifier qu'il s'agit d'un workflow au format API ComfyUI et que les modèles référencés sont installés.

## Lancer uniquement le site web

Ouvre le fichier `index.html` à la racine du dépôt. Aucun Python n'est nécessaire pour cette version web.
