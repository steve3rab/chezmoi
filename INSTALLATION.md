# Installation — TITAN AI STUDIO

## 1. Interface principale
- Windows 10 ou 11.
- Python 3.15.3 en 64 bits.
- Connexion Internet pour installer les dépendances.
- Lancer `launch.bat`, puis ouvrir http://127.0.0.1:7861.

## 2. Moteur 3D sans Blender
TITAN AI STUDIO utilise **Godot 4.x** pour charger les personnages 3D. Il n'est pas nécessaire d'installer ou d'utiliser Blender.

1. Installer Godot 4.x depuis https://godotengine.org/download/windows/.
2. Lancer `launch_godot.bat` ou ouvrir le dossier `godot/` dans Godot.
3. Télécharger le pack de personnages depuis https://broadside2037.itch.io/free-3d-anime-characters.
4. Extraire les modèles Virgil #43 et Golden #3866 au format GLB.
5. Exécuter `setup_characters.ps1` et sélectionner le GLB de Virgil puis celui d'Golden. Le script les copie dans les bons dossiers Godot.
6. Relancer `launch_godot.bat`. Godot importe directement les fichiers GLB et affiche les modèles dans la scène.

Le pack annonce une licence CC0 1.0, des rigs humanoïdes et des expressions faciales ; les animations ne sont pas incluses. Conserver le fichier de licence du pack. Voir [CHARACTER_ASSET_CATALOG.md](./CHARACTER_ASSET_CATALOG.md).

## 3. Installer la bibliothèque d'animations gratuite
Depuis le dossier du dépôt, exécuter dans PowerShell :
```powershell
.\\setup_animations.ps1
```
Le bouton principal exécute automatiquement `tools/setup_assets.py` : il télécharge la release GLB officielle de KinemIQ si elle manque, vérifie son SHA-256, extrait les fichiers et génère `godot/assets/asset_manifest.json`. Pour le faire séparément : `python tools/setup_assets.py`. Licence annoncée : CC0 1.0 ; conserve et vérifie la notice amont.

Après téléchargement, générer l'inventaire réel des clips et des os :
```powershell
python tools/inspect_glb_animations.py
```
Le rapport est écrit dans `godot/assets/animations/manifest.json`.

Important : les animations fournies sont sur un mannequin humanoïde commun. Elles ne sont pas encore transférées automatiquement aux avatars Virgil et Golden ; cela nécessite un retargeting propre à leurs squelettes.

## 4. Ce que fait le moteur Godot à ce stade
- Charge les fichiers GLB sans conversion Blender.
- Affiche les deux modèles dans une scène 3D verticale.
- Ajoute éclairage bleu/cyan à Kaïro et rouge à Varkhan.
- Lance une première animation intégrée si le modèle en contient une.

Ce visualiseur constitue la base technique. Les chorégraphies de combat, le retargeting d'animations externes, les dialogues synchronisés et l'export MP4 automatique restent à développer. Le moteur n'invente pas les animations absentes des modèles.

## 4. Production locale de l'épisode
Le bouton principal prépare les assets, inspecte les squelettes et importe les ressources dans Godot. Il n'exporte un MP4 que si les deux avatars possèdent des animations intégrées. Les animations KinemIQ ne sont pas automatiquement transférées sur ces avatars : si les clips manquent, le studio bloque l'export et affiche le diagnostic au lieu de produire une vidéo où seule la caméra bouge. Fal.ai, ElevenLabs et leurs clés API ne sont pas utilisés.

Prérequis avant la production :
- Godot 4 installé et détectable, ou chemin complet fourni dans `TITAN_GODOT`.
- FFmpeg détectable (voir section 5).
- Les modèles Virgil #43 et Golden #3866 présents dans `Téléchargements\\anime\\glb` (copie automatique vers `godot/assets/characters/`) ou déjà installés dans le projet.
- Import initial des GLB effectué par Godot.

Le rendu Godot reste une prévisualisation technique ; il ne constitue pas encore une chorégraphie de combat, un montage narratif de 80 secondes ou des dialogues synchronisés. Le studio ne doit pas être considéré comme un générateur d'épisode final avant validation du retargeting et des scènes.

## 5. FFmpeg (montage vidéo)
TITAN cherche automatiquement FFmpeg dans cet ordre :
1. La variable Windows `TITAN_FFMPEG`, si elle est renseignée.
2. Le `PATH` Windows (`ffmpeg`).
3. Le dossier Téléchargements du compte Windows courant : `Téléchargements\\ffmpeg\\bin\\ffmpeg.exe` (ou `Downloads\\ffmpeg\\bin\\ffmpeg.exe`). Si le dossier extrait porte un autre nom, TITAN vérifie aussi les sous-dossiers directs de Téléchargements qui contiennent `bin\\ffmpeg.exe`.

Tu n'as donc pas besoin de déplacer FFmpeg ni de modifier le PATH. Vérifie que le fichier est bien `ffmpeg.exe` dans le sous-dossier `bin`. Si ton dossier a une structure différente, définis `TITAN_FFMPEG` avec le chemin complet vers `ffmpeg.exe`.

## 6. Installation Python manuelle
```bat
py -3.15 -m venv .venv
.venv\\Scripts\\activate
python -m pip install --upgrade pip
python -m pip install --prefer-binary -r requirements.txt
python app.py
```

## 7. Dépannage
- Godot introuvable : installer Godot 4.x depuis le site officiel et ajouter son exécutable au PATH, ou modifier le chemin dans `launch_godot.bat`.
- Modèle absent : vérifier `Téléchargements\\anime\\glb` et les noms de fichiers (Virgil 43 et Golden 3866), ou exécuter `setup_characters.ps1` pour les sélectionner manuellement.
- Modèle non chargé : utiliser un fichier GLB valide avec rig et textures intégrées.
- Animations absentes : le pack personnage ne contient pas de clips ; les télécharger séparément et vérifier leur licence.
- Python incorrect : installer Python 3.15.3 64 bits.
- FFmpeg introuvable : vérifier `Téléchargements\\ffmpeg\\bin\\ffmpeg.exe`, ou définir `TITAN_FFMPEG` avec le chemin complet.
