# TITAN AI STUDIO — LE CHOC DES TITANS

**Un atelier de création manga pour concevoir des personnages, préparer des scènes et construire l'univers de LE CHOC DES TITANS.**

TITAN AI STUDIO est le projet principal de ce dépôt. L'ancien projet immobilier n'est plus maintenu ici.

## Accès rapide

- **Site web :** ouvrir [index.html](./index.html) dans un navigateur ou publier le dépôt avec GitHub Pages.
- **Application locale Python :** voir le dossier [titan-ai-studio](./titan-ai-studio/).
- **Installation Windows :** [guide d'installation](./titan-ai-studio/INSTALLATION.md).
- **Code de l'application :** [app.py](./titan-ai-studio/app.py).

## Fonctionnalités actuelles

### Studio web
- Présentation de l'univers et des combattants.
- Fiches de référence pour Kaïro et Varkhan.
- Construction et export de prompts de personnages.
- Export des profils au format JSON.
- Création d'un storyboard de six scènes et export texte.
- Interface utilisable localement dans un navigateur, sans framework à installer.

### Application Python
- Interface locale basée sur Gradio.
- Fiches et cartes de référence.
- Génération de prompts et de profils JSON.
- Préparation de storyboards.
- Connexion facultative à une instance ComfyUI locale via son API pour envoyer un workflow compatible.

## Personnages de l'univers

| Personnage | Identité | Pouvoir |
|---|---|---|
| **Kaïro** | Guerrier de la foudre, cheveux argentés, yeux bleus, manteau de samouraï noir, bleu et or, katana | Foudre céleste bleue — ultime : **Éclair du Néant** |
| **Varkhan** | Roi des flammes, cheveux rouge sombre, yeux rouges, armure d'obsidienne et cramoisie | Flammes rouges — ultime : **Annihilation Écarlate** |

## Démarrer le site

1. Télécharger ou cloner ce dépôt.
2. Ouvrir `index.html` dans un navigateur.
3. Pour une publication, activer GitHub Pages dans les paramètres du dépôt et sélectionner la branche `main`, dossier `/(root)`.

Aucune compilation n'est nécessaire pour le site statique.

## Démarrer l'application Python sous Windows

1. Installer Python 3.11 ou une version compatible récente et cocher **Add Python to PATH** pendant l'installation.
2. Ouvrir le dossier `titan-ai-studio`.
3. Lancer `launch.bat`.
4. Ouvrir l'adresse locale affichée dans le terminal.

Si le lanceur ne trouve pas Python, installer Python depuis [python.org](https://www.python.org/downloads/windows/) puis relancer `launch.bat`.

## Génération d'images : état réel

Le studio actuel prépare des prompts, des fiches et des storyboards. **Il ne contient pas encore de modèle génératif intégré et ne produit pas encore d'images par lui-même.**

Pour la génération neuronale, l'application Python peut envoyer un workflow à une instance **ComfyUI** déjà installée et démarrée localement, avec un modèle compatible et les ressources nécessaires. Il faut configurer le workflow dans ComfyUI.

La génération locale d'images ou, surtout, de vidéos demande beaucoup de mémoire et de puissance GPU. Sur un ordinateur avec seulement 8 Go de RAM et un circuit graphique intégré, les modèles de diffusion seront très limités, lents ou impossibles à exécuter. Le studio ne promet donc pas une génération vidéo locale fluide sur cette configuration.

## Structure du dépôt

```text
.
├── index.html                 # Studio web principal
└── titan-ai-studio/
    ├── app.py                 # Application locale Gradio
    ├── launch.bat             # Lanceur Windows
    ├── requirements.txt       # Dépendances Python
    ├── README.md              # Présentation technique
    └── INSTALLATION.md        # Installation et dépannage
```

## Feuille de route

- [x] Remplacer l'ancien site par TITAN AI STUDIO.
- [x] Créer les fiches initiales de Kaïro et Varkhan.
- [x] Créer les exports de prompts, profils et storyboards.
- [x] Ajouter une application Python locale.
- [ ] Intégrer un workflow de génération d'images prêt à l'emploi.
- [ ] Ajouter la gestion de modèles et de paramètres de génération.
- [ ] Développer un pipeline de création de séquences vidéo.
- [ ] Ajouter sauvegarde et organisation des projets.

Les éléments non cochés ne sont pas encore implémentés.

## Contribution

Les améliorations sont les bienvenues : interface, ergonomie, profils de personnages, outils de storyboard, workflows et documentation. Merci de décrire clairement les changements et de ne pas présenter une fonction expérimentale comme déjà opérationnelle.

---

**TITAN AI STUDIO — LE CHOC DES TITANS**  
*Imagine. Crée. Fais entrer les titans dans l'arène.*
