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

## Retargeting et garde-fous
Un retargeter runtime Godot est maintenant intégré (`godot/retarget_library.gd`). Il mappe les os par nom strictement identique, exige au moins 75 % de couverture du squelette cible et réécrit les pistes d'animation vers le Skeleton3D de chaque avatar. `godot/main.gd` tente d'importer les clips KinemIQ sur Virgil et Golden.

Ce mapping conservateur n'est pas une garantie de qualité anatomique : les axes locaux, poses de repos, proportions et root motion peuvent différer. Le rendu vérifie que chaque personnage possède un AnimationPlayer de retargeting en cours de lecture ; sinon l'export est annulé. La validation visuelle dans Godot avec les vrais GLB reste nécessaire avant de déclarer les mouvements conformes.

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
