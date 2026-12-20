# CATALOGUE DES ASSETS PERSONNAGES

Ce catalogue référence des modèles 3D existants retenus pour TITAN AI STUDIO. Les binaires ne sont pas inclus dans Git.

## Pack source
- Nom : 50 Free 3D Anime Characters (CC0)
- Page catalogue : https://broadside2037.com/free-3d-anime-characters
- Téléchargement : https://broadside2037.itch.io/free-3d-anime-characters
- Licence annoncée : CC0 1.0
- Formats proposés : GLB, FBX, VRM 0.x
- Caractéristiques du pack : modèles humanoïdes riggés, 67–69 os, 17 expressions faciales.
- Animations : aucune incluse dans ce pack.

## Personnage 1 — Kaïro
- Modèle : Virgil #43
- Fiche directe : https://broadside2037.com/vrchat-avatars/anime-blue-hair-virgil-43
- Traits du modèle : cheveux bleus/aqua en dégradé, visage anime, morphologie standard, t-shirt streetwear CULTure CULT.
- Identité dans le film : combattant agile, électricité bleu cyan.
- Ultime : Éclair du Néant.

## Personnage 2 — Varkhan
- Modèle : Golden #3866
- Fiche directe : https://broadside2037.com/vrchat-avatars/anime-demon-helmet-golden-3866
- Traits du modèle : casque Skull Devil, hoodie, masque/balaclava, épaules à pointes.
- Identité dans le film : antagoniste démoniaque, flammes rouge cramoisi.
- Ultime : Annihilation Écarlate.

## Installation locale prévue
1. Télécharger le pack depuis la page itch.io officielle.
2. Extraire uniquement Virgil #43 et Golden #3866 au format GLB.
3. Placer les deux fichiers dans `Téléchargements/anime/glb` (ou `Downloads/anime/glb`). Les noms doivent contenir `Virgil` et `43` pour Kaïro, `Golden` et `3866` pour Varkhan. Sinon, exécuter `setup_characters.ps1` et les sélectionner manuellement.
4. Le script ou le lancement de production copie les fichiers dans :
   - `godot/assets/characters/Kairo/Virgil_43.glb`
   - `godot/assets/characters/Varkhan/Golden_3866.glb`
5. Ouvrir les GLB directement dans Godot 4 et vérifier matériaux, squelette et expressions (aucun Blender requis).
6. Conserver les notices de licence à côté des fichiers.
7. Récupérer séparément des animations humanoïdes compatibles et vérifier leurs licences avant usage.

## État d'intégration
- [x] Deux modèles sources identifiés et associés aux rôles.
- [x] Bible, scénario, découpage et prompts adaptés à leurs apparences.
- [ ] Fichiers 3D téléchargés sur le PC de production.
- [ ] Animations compatibles importées et retargetées.
- [ ] Scènes Godot et retargeting automatisés.
- [ ] Rendu local complet relié au bouton principal.

Les fichiers modèles ne sont pas téléchargés automatiquement par le dépôt et ne doivent pas être copiés dans Git sans nécessité. Voir aussi [ANIMATION_RETARGETING.md](./godot/ANIMATION_RETARGETING.md) pour le protocole de retargeting sans Blender. Le pipeline actuel de génération d'images/voix n'est pas encore remplacé par le rendu 3D local.
