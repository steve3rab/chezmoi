# Installation et dépannage — TITAN AI STUDIO

## Prérequis

- Windows 10 ou 11.
- **Python 3.15.3 en version 64 bits**.
- Python Install Manager / commande `py`.
- Connexion Internet lors de la première installation.

Téléchargement officiel : https://www.python.org/downloads/release/python-3153/

Après installation, vérifie la version dans CMD :

```bat
py -3.15 --version
```

Elle doit afficher `Python 3.15.3`. Si nécessaire, avec Python Install Manager :

```bat
py install 3.15.3
```

## Lancement recommandé

1. Télécharge ou clone le dépôt.
2. Double-clique sur `launch.bat`.
3. Le script vérifie la version exacte, crée ou recrée `.venv` si nécessaire, installe les dépendances et démarre l'application.
4. Ouvre http://127.0.0.1:7861.

L'environnement virtuel du projet est isolé de l'installation Python globale. Si tu changes de version Python, le lanceur reconstruit automatiquement `.venv`.

## Installation manuelle

Dans CMD, à la racine du dépôt :

```bat
py -3.15 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app.py
```

Vérifie que `.venv` utilise bien Python 3.15.3 avant d'installer les dépendances.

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

Les mêmes contrôles sont exécutés automatiquement par GitHub Actions sous Python 3.15.3.

## Dépannage

- **Python 3.15.3 introuvable :** installe-le depuis le lien officiel ci-dessus ou exécute `py install 3.15.3`, puis relance.
- **L'environnement virtuel est ancien :** `launch.bat` détecte une version différente et recrée `.venv`.
- **Installation interrompue :** relance `launch.bat`; lis la première erreur affichée. Vérifie Internet et l'espace disque.
- **Port 7861 occupé :** ferme l'autre application ou définis `TITAN_PORT` avec un autre port.
- **ComfyUI hors ligne :** démarre-le et vérifie l'URL configurée.
- **Workflow refusé :** exporte le workflow depuis l'interface ComfyUI en mode API et vérifie que tous les modèles référencés sont installés.
- **Dossier outputs inaccessible :** vérifie les droits d'écriture du dossier du projet.

## Limites fonctionnelles

L'application n'embarque aucun modèle IA. Les planches graphiques générées par Pillow ne sont pas des images IA. La génération d'images est déléguée à ComfyUI lorsque celui-ci est installé et configuré. La génération vidéo n'est pas encore disponible.
