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

La première commande doit afficher `Python 3.15.3` et la seconde `64 bits`. Les paquets scientifiques requis, dont Pandas, ne sont pas disponibles pour toutes les architectures Python. Si nécessaire, installe Python 3.15.3 Windows 64 bits depuis le lien officiel ou utilise `py install 3.15.3` avec le Python Install Manager.

## Lancement recommandé

1. Télécharge ou clone le dépôt.
2. Double-clique sur `launch.bat`.
3. Le script vérifie la version exacte et l'architecture 64 bits, crée ou recrée `.venv` si nécessaire, met pip à jour, installe les dépendances en privilégiant les roues binaires et démarre l'application.
4. Ouvre http://127.0.0.1:7861.

L'environnement virtuel du projet est isolé de l'installation Python globale. Si tu changes de version Python ou d'architecture, le lanceur reconstruit automatiquement `.venv`.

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
- **Erreur `No matching distribution found for pandas` ou `ResolutionImpossible` :** vérifie que Python 3.15.3 est bien en 64 bits avec la commande de diagnostic ci-dessus. Supprime ensuite l'environnement virtuel pour repartir proprement :

  ```bat
  rmdir /s /q .venv
  launch.bat
  ```

  Si l'erreur persiste, copie le résultat des deux commandes de diagnostic ainsi que les lignes précédant `ResolutionImpossible`.
- **L'environnement virtuel est ancien :** `launch.bat` détecte une version ou architecture différente et recrée `.venv`.
- **Installation interrompue :** relance `launch.bat`; lis la première erreur affichée. Vérifie Internet et l'espace disque.
- **Port 7861 occupé :** ferme l'autre application ou définis `TITAN_PORT` avec un autre port.
- **ComfyUI hors ligne :** démarre-le et vérifie l'URL configurée.
- **Workflow refusé :** exporte le workflow depuis l'interface ComfyUI en mode API et vérifie que tous les modèles référencés sont installés.
- **Dossier outputs inaccessible :** vérifie les droits d'écriture du dossier du projet.

## Limites fonctionnelles

L'application n'embarque aucun modèle IA. Les planches graphiques générées par Pillow ne sont pas des images IA. La génération d'images est déléguée à ComfyUI lorsque celui-ci est installé et configuré. La génération vidéo n'est pas encore disponible.
