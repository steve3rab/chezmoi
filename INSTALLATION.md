# Installer TITAN AI STUDIO sous Windows

Tous les fichiers nécessaires sont directement à la racine du dépôt.

## Prérequis

- Windows 10 ou Windows 11.
- Python 3.11 ou 3.12 en version 64 bits.
- Connexion Internet lors de la première installation.
- 8 Go de RAM suffisent pour l'interface et les outils légers, mais pas pour garantir une génération d'images IA locale.

## Installation en un clic

1. Télécharge ou clone le dépôt.
2. Double-clique sur `launch.bat`.
3. Le script crée l'environnement Python `.venv`, installe les dépendances et démarre l'application.
4. Ouvre http://127.0.0.1:7861 dans ton navigateur.

Si Windows ne trouve pas Python, installe-le depuis https://www.python.org/downloads/windows/ en cochant **Add Python to PATH**, puis ferme et rouvre ta session de terminal.

## Installation manuelle

Ouvre CMD dans le dossier du dépôt, puis exécute :

```bat
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

## Fonctions disponibles

- Fiches Kaïro et Varkhan.
- Prompts et profils JSON exportables.
- Storyboard de six scènes.
- Cartes graphiques simples de référence.
- Connexion facultative à ComfyUI et envoi d'un workflow API JSON fourni.

Les fichiers créés sont enregistrés dans `outputs/` à la racine.

## Génération d'images et de vidéos : limites

L'application ne contient pas de modèle IA et ne réalise pas encore de génération text-to-image autonome. Les cartes produites localement sont des schémas graphiques de référence, pas des illustrations de diffusion.

Pour générer de vraies images, il faut installer ComfyUI séparément, télécharger un modèle compatible et configurer un workflow API. L'application peut transmettre ce workflow à ComfyUI lorsqu'il est lancé sur `http://127.0.0.1:8188`.

La génération vidéo n'est pas implémentée dans cette version. Avec 8 Go de RAM et un GPU intégré, les modèles de diffusion seront généralement très lents ou impossibles à exécuter.

## Dépannage

- **Python introuvable :** réinstaller Python 3.11/3.12 en activant l'option PATH.
- **Port 7861 déjà utilisé :** fermer l'autre application qui utilise ce port.
- **ComfyUI hors ligne :** vérifier qu'il est démarré sur `http://127.0.0.1:8188`.
- **Erreur de workflow :** vérifier qu'il s'agit d'un workflow au format API ComfyUI et que les modèles référencés sont installés.
