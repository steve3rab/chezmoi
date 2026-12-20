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
La bibliothèque KinemIQ fournit 35 animations humanoïdes GLB annoncées CC0 1.0. Le bouton principal les récupère automatiquement avec `tools/setup_assets.py` si elles ne sont pas déjà présentes. Pour lancer la préparation manuellement : `python tools/setup_assets.py`. Les fichiers sont installés dans `godot/assets/animations/` et inventoriés dans `godot/assets/asset_manifest.json`. Inventaire et licence : [godot/ANIMATIONS_LICENSE.md](./godot/ANIMATIONS_LICENSE.md).

Ces clips utilisent le mannequin/squelette commun KinemIQ. Ils ne sont pas encore retargetés sur Virgil #43 et Golden #3866 ; le visualiseur lit les animations intégrées aux modèles personnages quand elles existent.

## Préparation animation sans Blender
- Télécharger et vérifier la bibliothèque de 35 clips GLB CC0 : `setup_animations.ps1`.
- Inspecter les clips et les rigs : `python tools/inspect_glb_animations.py`.
- Protocole de retargeting Godot : [godot/ANIMATION_RETARGETING.md](./godot/ANIMATION_RETARGETING.md).

Le dépôt automatise maintenant le téléchargement vérifié et l'inspection GLB. Le retargeting sur les avatars reste à construire et à valider sur les fichiers réels.

## Moteur 3D sans Blender
Le projet utilise Godot 4 et son import glTF/GLB natif. Aucun Blender n'est nécessaire. Le projet Godot charge les deux fichiers GLB, lit les animations intégrées si elles existent et ajoute un éclairage de scène avec les auras de couleur correspondantes. Godot est un moteur gratuit et open source.

Le projet Godot est actuellement un visualiseur/scène de base : les animations de combat, le retargeting, la synchronisation des voix et l'export MP4 automatisé ne sont pas encore implémentés.

## Production automatique actuelle
Le bouton principal n'utilise aucune API cloud. Il prépare les ressources, importe les GLB dans Godot et vérifie que les deux avatars possèdent des animations embarquées. Il bloque l'export si cette condition n'est pas satisfaite : les clips KinemIQ ne sont pas encore retargetés sur Virgil et Golden, et nous ne voulons plus produire une vidéo où seule la caméra bouge. Le rendu de combat, les dialogues synchronisés et le montage narratif restent à développer.

## Liens
- Godot : https://godotengine.org/
- Documentation formats GLB/glTF : https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html
- Pack de personnages : https://broadside2037.itch.io/free-3d-anime-characters

Les ressources externes doivent être utilisées conformément à leurs licences. Conserver les notices de licence avec les fichiers téléchargés.
\n## Architecture et état réel\nVoir [STUDIO_PIPELINE.md](./STUDIO_PIPELINE.md) pour les étapes, les dépendances et les limites techniques. La modification du dépôt ne télécharge pas les modèles sur ton PC : le premier lancement doit pouvoir accéder à Internet pour récupérer la bibliothèque KinemIQ. Aucun test Godot local n'a été exécuté depuis cette session.\n