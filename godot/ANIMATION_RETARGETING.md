# Retargeting runtime — TITAN AI STUDIO

## Pipeline automatisé
1. `tools/setup_assets.py` télécharge KinemIQ, vérifie le SHA-256, inspecte chaque GLB et écrit `godot/assets/asset_manifest.json`.
2. Godot importe les GLB en headless.
3. `godot/main.gd` charge chaque GLB d'animation KinemIQ et appelle `godot/retarget_library.gd` pour chaque avatar.
4. Le retargeter cherche les noms d'os strictement identiques entre le squelette source et le squelette cible. Il ne devine pas les os ambigus. Il crée une AnimationLibrary dédiée, réécrit les chemins des pistes d'os vers le Skeleton3D cible et conserve uniquement les pistes mappées.
5. Le rendu vérifie que KAIROActor et VARKHANActor ont chacun un AnimationPlayer de retargeting en cours de lecture. Sinon l'export est annulé.

## Pourquoi le mapping est volontairement strict
Les noms d'os ne sont pas la seule condition d'un bon retargeting. Les axes locaux, les poses de repos, les proportions, les chaînes parent-enfant et le root motion doivent aussi correspondre. Le script applique uniquement les correspondances exactes et exige une couverture de 75 % des os cibles. Cette couverture est un filtre de sécurité, pas une preuve de qualité visuelle.

Si un avatar ne respecte pas cette condition, il faut établir un BoneMap/SkeletonProfileHumanoid spécifique après inspection de son GLB et corriger les offsets/poses de repos. Aucun mapping n'est inventé.

## Contrôle et diagnostic
- Manifeste : `godot/assets/asset_manifest.json`.
- Retargeter : `godot/retarget_library.gd`.
- Scène de test : `godot/main.tscn`.
- Aperçu : `launch_godot.bat`.
- Production : bouton unique dans `launch.bat`.

## Limites
Le code de retargeting est maintenant intégré, mais le rendu visuel n'a pas été exécuté dans cette session sur les GLB réels. La couverture osseuse ne garantit pas une animation anatomiquement correcte. La validation finale doit être faite dans Godot sur Virgil #43 et Golden #3866, notamment sur marche, course, saut et coups.
