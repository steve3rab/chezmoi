# TITAN AI STUDIO — LE CHOC DES TITANS

Studio local de préproduction et de création du court-métrage *Le Choc des Titans*.

## Démarrage
- Interface de production : `launch.bat` (Python 3.15.3).
- Aperçu 3D sans Blender : `launch_godot.bat` (Godot 4.x).
- Guide : [INSTALLATION.md](./INSTALLATION.md).

## Personnages basés sur des ressources existantes
- **Kaïro** : avatar anime Virgil #43, cheveux bleus/aqua et t-shirt streetwear ; pouvoir de foudre cyan.
- **Varkhan** : avatar anime Golden #3866, casque démoniaque et hoodie ; pouvoir de flammes cramoisies.
- Catalogue et licences : [CHARACTER_ASSET_CATALOG.md](./CHARACTER_ASSET_CATALOG.md).

Les modèles GLB ne sont pas redistribués dans Git. Les fichiers téléchargés sont conservés dans `Téléchargements/anime/glb` (ou `Downloads/anime/glb`). Le lancement de la production repère les fichiers nommés avec Virgil/43 et Golden/3866 puis les copie dans les chemins Godot attendus. `setup_characters.ps1` permet aussi cette copie, avec sélection manuelle si les noms des GLB ne correspondent pas.

## Animations 3D réutilisées
La bibliothèque KinemIQ fournit 35 animations humanoïdes GLB annoncées CC0 1.0. Pour les récupérer automatiquement, exécuter `setup_animations.ps1`. Les fichiers sont installés dans `godot/assets/animations/`. Inventaire et licence : [godot/ANIMATIONS_LICENSE.md](./godot/ANIMATIONS_LICENSE.md).

Ces clips utilisent le mannequin/squelette commun KinemIQ. Ils ne sont pas encore retargetés sur Virgil #43 et Golden #3866 ; le visualiseur lit les animations intégrées aux modèles personnages quand elles existent.

## Préparation animation sans Blender
- Télécharger et vérifier la bibliothèque de 35 clips GLB CC0 : `setup_animations.ps1`.
- Inspecter les clips et les rigs : `python tools/inspect_glb_animations.py`.
- Protocole de retargeting Godot : [godot/ANIMATION_RETARGETING.md](./godot/ANIMATION_RETARGETING.md).

Le dépôt prépare la récupération et l'audit des animations ; leur retargeting sur les avatars reste à valider après téléchargement des modèles.

## Moteur 3D sans Blender
Le projet utilise Godot 4 et son import glTF/GLB natif. Aucun Blender n'est nécessaire. Le projet Godot charge les deux fichiers GLB, lit les animations intégrées si elles existent et ajoute un éclairage de scène avec les auras de couleur correspondantes. Godot est un moteur gratuit et open source.

Le projet Godot est actuellement un visualiseur/scène de base : les animations de combat, le retargeting, la synchronisation des voix et l'export MP4 automatisé ne sont pas encore implémentés.

## Production automatique actuelle
Le bouton principal n'utilise plus Fal.ai ni ElevenLabs. Il lance le rendu local de la scène Godot (`godot/render_episode.gd`), capture les images de la scène 3D et les assemble avec FFmpeg. Il n'y a pas de génération d'images IA ni de clé API. La première version rend six compositions de la scène ; le retargeting KinemIQ, les chorégraphies, les dialogues synchronisés et le montage narratif complet restent à développer. Un fichier audio local placé dans `godot/assets/audio/` est ajouté s'il existe ; sinon la vidéo est silencieuse.

## Liens
- Godot : https://godotengine.org/
- Documentation formats GLB/glTF : https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html
- Pack de personnages : https://broadside2037.itch.io/free-3d-anime-characters

Les ressources externes doivent être utilisées conformément à leurs licences. Conserver les notices de licence avec les fichiers téléchargés.
