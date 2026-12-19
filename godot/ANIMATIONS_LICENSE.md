# Bibliothèque d'animations — KinemIQ

- Source : https://github.com/Kinemiq/free-game-animations
- Release : https://github.com/Kinemiq/free-game-animations/releases/tag/v1.0
- Archive : KinemIQ_Free_Animations_CC0_GLB.zip
- Licence annoncée : CC0 1.0.
- Contenu annoncé : 35 animations humanoïdes, 66 os, 30 images/seconde, plus un mannequin.
- Mouvements : repos, marche, course, sprint, accroupissement, sauts, roulade, coups, réactions aux impacts, mort, se relever, danse, escalade, ramassage et mouvements d'épée.
- SHA-256 publié : 64ca5ab4a92c9da079c5e88ca509391b0a58a24ccf2a1307b16e2f0fc6b23ffc.

Le script setup_animations.ps1 télécharge l'archive officielle et extrait les GLB dans godot/assets/animations/. L'archive binaire n'est pas copiée dans Git : elle est récupérée depuis la release officielle au moment de l'installation.

Les clips utilisent un squelette humanoïde commun avec mannequin. Ils ne sont pas encore retargetés sur Virgil #43 et Itzel #5459. Le retargeting doit être validé séparément pour chaque rig.
