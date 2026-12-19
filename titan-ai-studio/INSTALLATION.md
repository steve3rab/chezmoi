# Installation Windows

Le site principal dans la racine du dépôt n'est pas modifié. TITAN AI STUDIO se lance indépendamment sur le port local 7861.

## Prérequis
- Windows 10 ou 11
- Python 3.11 ou 3.12 64 bits
- 8 Go de RAM : suffisant pour l'interface et les outils légers
- Connexion Internet pour télécharger les dépendances Python

## Démarrage simple
1. Télécharger le dépôt ou récupérer le sous-dossier `titan-ai-studio`.
2. Double-cliquer sur `launch.bat`.
3. Le script crée un environnement virtuel et installe les dépendances.
4. Le navigateur doit ouvrir manuellement l'adresse http://127.0.0.1:7861 si elle ne s'ouvre pas.

## Démarrage manuel
Dans CMD ouvert dans le dossier `titan-ai-studio` :

```bat
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

## Fonctionnalités actuelles
- Fiches de personnages Kaïro et Varkhan.
- Export des prompts en TXT et des fiches en JSON.
- Storyboard de six scènes.
- Diagnostic de connexion à ComfyUI et envoi de workflows API JSON.
- L'application tourne en local et n'exige aucune clé API.

## Limites clairement établies
La fiche visuelle intégrée est une planche graphique locale de référence, pas une image produite par un réseau de diffusion. Pour générer une véritable illustration IA, un modèle compatible doit être installé dans ComfyUI. Un ordinateur avec GPU intégré et 8 Go de RAM ne pourra généralement pas exécuter confortablement les gros modèles d'image/vidéo ; il faut commencer par un modèle léger et de très petites résolutions, ou utiliser plus tard une machine équipée d'un GPU adapté.

## Important : préserver le site immobilier
Ne pas remplacer les fichiers `index.html`, `assets/css/styles.css` et `assets/js/app.js` à la racine. Le studio est volontairement isolé dans ce sous-dossier.
