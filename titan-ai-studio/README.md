# TITAN AI STUDIO

Application locale pour préparer des images de personnages manga et composer des vidéos verticales.

## Compatibilité du poste

Cible initiale : Windows, 8 Go de RAM, GPU intégré. Les modèles de génération d'images lourds ne sont pas inclus ni lancés automatiquement : le logiciel fonctionne d'abord en mode léger avec modèles locaux optionnels via ComfyUI. Sur ce matériel, la génération par diffusion peut être lente ou échouer ; l'interface reste utilisable pour préparer les prompts et composer des planches.

## Installation

1. Installer Python 3.11+ depuis https://www.python.org/downloads/windows/
2. Depuis ce dossier :
   ```powershell
   py -3.11 -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   python app.py
   ```
3. Ouvrir http://127.0.0.1:7860

Si PowerShell bloque l'activation, utiliser CMD :
```bat
.venv\Scripts\activate.bat
```

## Génération d'images

- Mode intégré : crée une planche de référence visuelle typographique/simple à partir des profils de Kaïro et Varkhan, sans appeler de service externe.
- Mode ComfyUI : si ComfyUI tourne localement sur http://127.0.0.1:8188 et expose un workflow API configuré, la version future pourra demander une génération à un checkpoint compatible.
- Cette première intégration prépare des prompts et exporte les profils JSON/texte. Elle ne prétend pas faire du text-to-image neuronal sans modèle installé.

Pour connecter une génération locale réelle, installer séparément ComfyUI et un checkpoint de modèle autorisé dont la taille et la licence conviennent. Un GPU intégré et 8 Go de RAM ne sont pas une configuration recommandée pour une génération diffusion confortable.

## Protection du site existant

Le studio est dans son propre sous-dossier ; le site immobilier à la racine du dépôt reste inchangé.
