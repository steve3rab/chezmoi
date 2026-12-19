# TITAN AI STUDIO — LE CHOC DES TITANS

Bienvenue dans le dépôt de **TITAN AI STUDIO**, l'atelier local de création de l'univers manga *Le Choc des Titans*.

Tout le projet est directement à la racine du dépôt. Aucun sous-dossier ni fichier `index.html` n'est nécessaire.

## Démarrage rapide — Windows

1. Installe Python 3.11 ou 3.12 en version 64 bits : https://www.python.org/downloads/windows/
2. Télécharge ou clone ce dépôt.
3. Double-clique sur `launch.bat`.
4. Ouvre http://127.0.0.1:7861 dans ton navigateur.

Guide détaillé : [INSTALLATION.md](./INSTALLATION.md).

## Fonctionnalités actuelles

- Fiches de référence pour Kaïro et Varkhan.
- Création et export de prompts en TXT.
- Export des profils de personnages en JSON.
- Storyboard de six scènes avec export texte.
- Création de cartes graphiques simples de référence avec Pillow.
- Connexion facultative à ComfyUI pour transmettre un workflow API JSON configuré.

## Les deux titans

**Kaïro — guerrier de la foudre**
- Cheveux blancs argentés, yeux bleus.
- Long manteau samouraï noir, bleu et or ; katana.
- Pouvoir : foudre céleste bleue.
- Ultime : **Éclair du Néant**.

**Varkhan — roi des flammes**
- Cheveux rouge sombre, yeux rouges.
- Armure d'obsidienne et cramoisie.
- Pouvoir : flammes rouges.
- Ultime : **Annihilation Écarlate**.

## Génération IA : état réel

Cette version prépare les prompts, profils et storyboards. Les cartes créées localement sont des planches graphiques simples, pas des images générées par un réseau neuronal.

La génération d'images IA nécessite une instance ComfyUI installée séparément, un modèle compatible et un workflow API configuré. Aucun checkpoint IA n'est fourni dans ce dépôt. La génération vidéo n'est pas encore implémentée.

Avec 8 Go de RAM et un GPU intégré, la génération locale par diffusion sera très limitée et potentiellement lente ou impossible. L'interface et les outils de préparation restent utilisables.

## Fichiers du projet

```text
.
├── app.py
├── launch.bat
├── requirements.txt
├── README.md
└── INSTALLATION.md
```

Les fichiers créés par l'application sont enregistrés dans le dossier `outputs/`.

## Feuille de route

- [x] Application Python locale.
- [x] Fiches initiales Kaïro et Varkhan.
- [x] Prompts et profils JSON exportables.
- [x] Storyboard de six scènes.
- [x] Connexion facultative à ComfyUI.
- [ ] Workflow de génération d'images prêt à l'emploi.
- [ ] Gestion intégrée des modèles et paramètres.
- [ ] Outils de création vidéo.
- [ ] Sauvegarde et gestion de projets.

Les cases non cochées correspondent à des fonctions à développer.

---

**TITAN AI STUDIO**  
*Imagine. Crée. Fais entrer les titans dans l'arène.*
