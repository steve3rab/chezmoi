# Bible de continuité des personnages — TITAN AI STUDIO

Cette bible définit les éléments qui ne doivent pas changer entre les images. Les poses, expressions, cadrages et décors peuvent varier ; l'identité visuelle reste canonique.

## Kaïro — guerrier de la foudre

- Cheveux : blancs argentés, mèches hérissées.
- Yeux : bleus / bleu électrique.
- Vêtement signature : long manteau samouraï noir, bleu et doré.
- Accessoire : katana.
- Pouvoir : foudre céleste bleue.
- Attaque ultime : Éclair du Néant.
- Palette de référence : nuit bleu-noir, bleu électrique, argent lumineux.

## Varkhan — roi des flammes

- Cheveux : rouge sombre, ébouriffés.
- Yeux : rouges incandescents.
- Vêtement signature : armure d'obsidienne noire avec accents cramoisis.
- Silhouette : masculine, puissante et imposante.
- Pouvoir : flammes destructrices rouges.
- Attaque ultime : Annihilation Écarlate.
- Palette de référence : obsidienne, cramoisi, braise.

## Protocole anti-régression

1. Ne jamais mélanger les attributs des deux personnages.
2. Conserver le même modèle IA et la même version de modèle pour une série.
3. Réutiliser la même image de référence validée pour le personnage (image-to-image, IP-Adapter ou ControlNet Reference selon les outils disponibles).
4. Garder une graine fixe pour les variations d'une même scène ; changer la graine uniquement pour explorer une nouvelle composition.
5. Conserver le prompt positif et le prompt négatif exportés par TITAN AI STUDIO.
6. Comparer chaque nouvelle image à la référence canonique : visage, cheveux, yeux, costume, accessoires, silhouette et couleurs.
7. Si un trait dérive, revenir à la référence canonique et régénérer. Ne pas modifier la bible pour justifier une dérive accidentelle.

## Ce que le verrouillage fait — et ne fait pas

L'application injecte une consigne de continuité, un prompt négatif propre à chaque personnage et une empreinte SHA-256 des attributs canoniques dans le profil JSON. Cela rend les profils traçables et les prompts plus stricts.

Un prompt seul ne peut pas garantir une identité parfaite : le résultat dépend du modèle, de la graine, du workflow et des références visuelles. Pour une cohérence forte, utiliser une image de référence stable et les outils de référence du moteur IA.
