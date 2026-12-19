# Préparation animation et retargeting

## Ressource source
Bibliothèque KinemIQ, 35 animations humanoïdes GLB, release v1.0, licence annoncée CC0 1.0. L'archive est téléchargée par `setup_animations.ps1`, vérifiée par SHA-256, puis extraite sous `godot/assets/animations/`.

## Étapes déjà automatisées dans le dépôt
1. Télécharger l'archive officielle et vérifier son empreinte.
2. Extraire tous les GLB sans aplatir les sous-dossiers.
3. Analyser les noms de clips, les squelettes et le nombre d'os avec `python tools/inspect_glb_animations.py`.
4. Générer un inventaire local `godot/assets/animations/manifest.json`.

## Retargeting prévu dans Godot (sans Blender)
Godot prend en charge le retargeting humanoïde dans son importeur de scènes. La documentation officielle indique qu'il faut définir un BoneMap et un SkeletonProfileHumanoid sur le squelette cible et sur la source, puis importer la source comme AnimationLibrary. L'auto-mapping dépend des noms de bones ; les poses de repos et orientations doivent aussi être compatibles.

Procédure à réaliser après téléchargement des avatars :
1. Ouvrir le projet `godot/` avec Godot 4.x.
2. Sélectionner le GLB d'un avatar, ouvrir les paramètres d'import avancés, sélectionner son Skeleton3D et créer un BoneMap avec SkeletonProfileHumanoid.
3. Contrôler les correspondances automatiques ; noter les os manquants ou ambigus. Ne pas forcer une correspondance incertaine.
4. Pour chaque GLB KinemIQ destiné à être partagé, sélectionner l'import en AnimationLibrary et configurer le BoneMap/SkeletonProfileHumanoid sur son squelette source.
5. Réimporter, puis charger la bibliothèque dans l'AnimationPlayer de l'avatar.
6. Tester séparément idle, marche, course, saut et attaques ; vérifier pieds, mains, épaules, accessoires, proportions et root motion.
7. Si les avatars ont des os non standard ou une pose de repos trop différente, documenter le mapping spécifique avant d'étendre aux clips de combat.

## Limites non masquées
- Les binaires Virgil/Itzel ne sont pas présents dans Git et ne sont pas encore audités.
- Le mapping exact des os ne peut pas être écrit honnêtement avant inspection des GLB réels.
- Le retargeting Godot s'effectue dans l'importeur ; ce dépôt ne prétend pas avoir déjà retargeté ou validé les clips sur les deux avatars.
- Le script d'inspection est préparé mais doit être exécuté sur les fichiers téléchargés pour produire le manifeste réel.

Documentation Godot : https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/retargeting_3d_skeletons.html
