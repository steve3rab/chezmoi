# Installation et dépannage — TITAN AI STUDIO

## Prérequis

- Windows 10 ou 11.
- **Python 3.15.3 en version 64 bits (x86-64 ou ARM64)**.
- Python Install Manager / commande `py`.
- Connexion Internet lors de la première installation.

Téléchargement officiel : https://www.python.org/downloads/release/python-3153/

Après installation, vérifie la version dans CMD :

```bat
py -3.15 --version
py -3.15 -c "import struct,platform; print(platform.machine(), struct.calcsize('P')*8, 'bits')"
```

La première commande doit afficher `Python 3.15.3` et la seconde `64 bits`.

## Lancement recommandé

1. Télécharge ou clone le dépôt.
2. Double-clique sur `launch.bat`.
3. Le script vérifie la version exacte et l'architecture 64 bits, crée ou recrée `.venv` si nécessaire, met pip à jour, installe les dépendances en privilégiant les roues binaires et démarre l'application.
4. Ouvre http://127.0.0.1:7861.

Le projet utilise Gradio 6.x, Pandas 3.x, Pillow 13.x et fal-client. Les images et les voix sont générées dans le cloud ; FFmpeg effectue le montage vidéo local.

## Installation manuelle

Dans CMD, à la racine du dépôt :

```bat
py -3.15 -m venv .venv
.venv\\Scripts\\activate
python -m pip install --upgrade pip
python -m pip install --prefer-binary -r requirements.txt
python app.py
```

Vérifie que `.venv` utilise bien Python 3.15.3 en 64 bits avant d'installer les dépendances.

## Configuration cloud — obligatoire pour fabriquer un épisode

1. Crée une clé API sur [fal.ai](https://fal.ai/) et une clé API sur [ElevenLabs](https://elevenlabs.io/).
2. Dans ElevenLabs, choisis deux voix et copie leurs identifiants : une pour Kaïro, une pour Varkhan.
3. Installe FFmpeg pour Windows et ajoute son dossier `bin` à la variable système `PATH`. Vérifie dans CMD avec `ffmpeg -version`.
4. Définis les variables d'environnement Windows ci-dessous, puis ferme et relance TITAN AI STUDIO.

Exemple dans PowerShell (remplace les valeurs par tes vraies clés et identifiants) :

```powershell
[Environment]::SetEnvironmentVariable("FAL_KEY", "TA_CLE_FAL", "User")
[Environment]::SetEnvironmentVariable("ELEVENLABS_API_KEY", "TA_CLE_ELEVENLABS", "User")
[Environment]::SetEnvironmentVariable("TITAN_KAIRO_VOICE_ID", "ID_VOIX_KAIRO", "User")
[Environment]::SetEnvironmentVariable("TITAN_VARKHAN_VOICE_ID", "ID_VOIX_VARKHAN", "User")
```

Ferme puis rouvre le terminal et lance `launch.bat`. Les clés ne doivent jamais être ajoutées au dépôt GitHub. Le fichier `.env.example` est un modèle sans secret réel ; l'application lit les variables d'environnement Windows.

Au clic, l'agent génère les images des plans via fal.ai, les dialogues via ElevenLabs, puis assemble un MP4 vertical avec FFmpeg. Les générations peuvent prendre du temps et sont facturées par les fournisseurs. L'export actuel est un montage d'images fixes avec mouvements de caméra et dialogues ; il ne s'agit pas encore d'une animation complète de personnages.

## ComfyUI

Installe ComfyUI séparément, télécharge un checkpoint compatible et configure un workflow exporté au format API JSON. Par défaut, l'application contacte `http://127.0.0.1:8188`.

Pour utiliser une autre adresse racine HTTP(S), définis `TITAN_COMFYUI_URL` avant de lancer l'application. L'adresse ne doit contenir ni identifiants, ni chemin, ni paramètres.

Les workflows sont limités à 2 Mo et les requêtes réseau ont un délai maximal. N'expose pas ComfyUI ou l'interface sur Internet sans protection adaptée.

## Tests

Avec les dépendances installées :

```bat
python -m unittest discover -s tests -v
python -m compileall -q app.py tests
```

## Dépannage

- **Python 3.15.3 introuvable :** installe-le depuis le lien officiel ci-dessus ou exécute `py install 3.15.3`, puis relance.
- **Erreur Pillow / zlib / `Failed building wheel for Pillow` :** vérifie que `requirements.txt` contient `Pillow>=13.0,<14.0`, que Python 3.15.3 est en 64 bits et que pip est à jour. Supprime ensuite `.venv` et relance `launch.bat` afin de repartir proprement.
- **Erreur Pandas :** vérifie que `requirements.txt` contient `gradio>=6.34,<7.0` et `pandas>=3.0.6,<4.0`.
- **L'environnement virtuel est ancien :** supprime `.venv` puis relance `launch.bat`.
- **Installation interrompue :** relance `launch.bat`; lis la première erreur affichée. Vérifie Internet et l'espace disque.
- **Port 7861 occupé :** ferme l'autre application ou définis `TITAN_PORT` avec un autre port.
- **ComfyUI hors ligne :** démarre-le et vérifie l'URL configurée.
- **Workflow refusé :** exporte le workflow depuis l'interface ComfyUI en mode API et vérifie que tous les modèles référencés sont installés.
- **Dossier outputs inaccessible :** vérifie les droits d'écriture du dossier du projet.

## Limites fonctionnelles

L'application n'embarque aucun modèle IA. Elle appelle fal.ai et ElevenLabs avec tes clés API, puis utilise FFmpeg pour produire le MP4. Les images fixes sont animées par un léger mouvement de caméra ; la génération de véritables séquences vidéo reste une évolution future.
