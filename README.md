# Maison & Projet

Application web personnelle pour préparer un achat immobilier : budget, estimation de financement, biens repérés, visites, checklist et notes.

## Démarrer

Aucune dépendance ni compilation n'est nécessaire. Depuis la racine du dépôt :

```bash
python3 -m http.server 8000
```

Ouvrir http://localhost:8000. Vous pouvez aussi utiliser l'extension Live Server de VS Code.

## Fonctionnalités

- Tableau de bord et progression du projet
- Budget global et estimation indicative de mensualité (crédit + assurance)
- Liste des biens avec prix, surface, statut, lien d'annonce et notes
- Agenda des visites
- Checklist des démarches
- Carnet de notes avec sauvegarde automatique locale

## Données et limites

Les données sont stockées dans le localStorage du navigateur, sur l'appareil utilisé. Il n'y a pas de compte, de serveur, de synchronisation ni de sauvegarde distante. Effacer les données du navigateur peut supprimer le projet. Évitez d'y enregistrer des documents sensibles.

Les annonces et chiffres initiaux sont fictifs et servent d'exemples.

## Estimation financière

La simulation utilise une formule d'amortissement mensuel et ajoute une estimation simple de l'assurance. Les frais d'acquisition sont paramétrables : ils varient selon le type de bien, le département et la situation. Les frais de garantie et de dossier ne sont pas inclus par défaut. Les estimations ne constituent ni une offre de prêt, ni un conseil financier, fiscal ou juridique. Confirmez les paramètres auprès d'une banque et d'un notaire.

## Structure

- index.html
- assets/css/styles.css
- assets/js/app.js
- assets/js/data.js

Pistes d'évolution : export de sauvegarde, comparateur de coût de détention, espace documentaire sécurisé, synchronisation multi-appareils et tests automatisés.
