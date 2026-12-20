# Architecture de production — TITAN AI STUDIO

## Objectif
Un studio local Windows, à coût logiciel de 0 €, avec un seul bouton de production. Aucun compte cloud, crédit ou clé API n'est requis pour le pipeline Godot/FFmpeg.

## Chaîne réelle
1. Vérification des exécutables Python, Godot 4 et FFmpeg.
2. Repérage des modèles Virgil #43 et Golden #3866 dans `Téléchargements/anime/glb`.
3. Téléchargement de la release KinemIQ depuis sa source officielle, contrôle SHA-256, extraction sécurisée.
4. Lecture des métadonnées GLB 2.0 sans dépendance Python externe ; inventaire des animations, squelettes et joints.
5. Import des ressources dans Godot.
6. Rendu Godot des scènes et encodage MP4 FFmpeg, uniquement lorsque les conditions d'animation demandées sont réunies.

## Limite importante : retargeting
La bibliothèque KinemIQ et les avatars Broadside sont des squelettes distincts. Avoir des noms de bones ou un nombre d'os proches ne garantit pas une animation correcte. Le manifeste produit par `tools/setup_assets.py` donne les données nécessaires pour concevoir les BoneMap/SkeletonProfileHumanoid Godot. Il ne prétend pas effectuer un retargeting qu'il n'a pas validé.

Tant que les deux avatars n'ont pas des clips réellement jouables, le studio doit signaler le blocage plutôt que fabriquer une vidéo composée uniquement de changements de caméra. C'est volontaire : une vidéo muette ou figée ne doit pas être présentée comme un épisode animé.

## Librairies et outils
- Python standard library : téléchargement vérifié, inspection GLB, manifestes, orchestration et validation.
- Gradio : interface locale à un bouton.
- Godot 4 : import glTF/GLB, scène 3D, squelettes et rendu.
- FFmpeg : encodage vidéo/audio.
- Pillow : utilitaires de préproduction existants.
- Aucun modèle IA cloud dans le chemin de rendu local.

## Répartition des statuts
- Publié dans Git : scripts, orchestration, documentation.
- Téléchargé sur le PC : dépend des actions de lancement local ; non visible depuis GitHub.
- Retargeting et chorégraphie : à finaliser après inspection des rigs réels.
- Test de rendu sur le PC : à effectuer localement ; aucune réussite n'est revendiquée sans journal d'exécution.
