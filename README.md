# Maison & Projet

Assistant web personnel pour préparer un achat immobilier en France, en résidence principale, secondaire ou investissement locatif.

## Fonctionnalités

- Interface simplifiée centrée sur trois entrées : Mon projet, Mes biens et Mon suivi. Les réglages détaillés sont repliés et facultatifs.
- Tableau de bord automatique : capacité d’emprunt théorique, mensualité cible, taux d’effort, coût complet estimé de chaque bien et indication « dans l’enveloppe / à revoir » calculés à partir des données saisies.

- Comparateur d'annonces : prix/m², chambres, DPE, taxe foncière, charges, travaux, frais d'agence et coût d'acquisition provisionné.
- Carnet de prospection Leboncoin : mémorisation de l'URL de recherche, ouverture du site, ajout manuel assisté des annonces (lien, prix, surface, pièces, chambres, DPE, charges, taxe foncière, travaux, description et notes), comparaison et suivi du statut.
- Critères de recherche enregistrés par défaut : budget de 120 000 à 280 000 €, au moins 2 chambres, priorité à Palaiseau et aux communes voisines ; les annonces d'Île-de-France restent admissibles.
- Bien actif partagé : un bien sélectionné alimente les hypothèses du financement et de l'analyse locative, pour éviter de ressaisir le prix et les travaux.
- Simulateur de crédit : mensualité, assurance, intérêts, apport, frais, taux d'effort indicatif, capacité d’emprunt et échéancier d’amortissement mensuel complet et récapitulatif annuel.
- Comparaison des propositions de banques et courtiers : taux nominal, TAEG, assurance, durée, mensualité, frais de courtage, dossier et garantie ; classement indicatif par coût du crédit estimé.
- Repères de taux du marché datés et sourcés (baromètre national hors assurance), à distinguer des offres personnalisées de chaque banque.
- Parcours de vente / revente : checklist par étape, échéances et progression, en complément du parcours d’achat.
- Investissement locatif : rendement brut, rendement simplifié après charges renseignées et cash-flow avant impôt.
- Repères réglementaires : HCSF, TAEG, taux d'usure, DPE, audit énergétique, diagnostics, PTZ, frais d'acquisition et fiscalité locative.
- Parcours d'achat et checklist personnalisable.
- Export/import JSON des données.

## Démarrer

Aucune dépendance ni compilation n'est nécessaire. Pour un lancement local fiable, depuis la racine du dépôt :

```bash
python3 -m http.server 8000
```

Ouvrir http://localhost:8000. Vous pouvez aussi utiliser Live Server dans VS Code. L'ouverture directe de index.html peut fonctionner, mais le serveur local évite les restrictions de certains navigateurs sur les modules JavaScript.

## Données

Toutes les données sont conservées dans le localStorage du navigateur. Il n’y a pas de compte, backend, synchronisation ou sauvegarde distante. Exportez régulièrement votre projet en JSON. Ne stockez pas de documents sensibles. Le collage du texte d’annonce est analysé localement en JavaScript : aucune donnée n’est envoyée à un serveur.

Les anciennes données locales sont complétées automatiquement au premier chargement avec les nouveaux champs de financement et de suivi de vente. L'application ne lit pas automatiquement les annonces Leboncoin : copiez le texte visible et utilisez l’import local, puis vérifiez les champs préremplis. Les annonces, offres bancaires, contacts de courtiers, repères de taux et échéances de vente restent dans les données locales exportables. Aucun taux individuel de banque n’est récupéré automatiquement : saisissez les barèmes datés ou les offres réellement reçues.

## Méthodes et limites

- Crédit : amortissement mensuel à taux nominal constant ; l’échéancier détaille les échéances et les agrégats annuels. Assurance approximée par un taux annuel appliqué au capital initial. Le PTZ est affiché séparément avec un remboursement linéaire simplifié sans différé ; ce n’est pas son échéancier contractuel. Les prêts à paliers, différés, PTZ amortissable, taux variables, modulation, remboursement anticipé et quotités d’assurance nécessitent une simulation détaillée.
- Capacité d’emprunt : calcul simplifié à partir de 35 % des revenus mensuels et des mensualités de crédits existants, avec assurance estimée. Le reste à vivre est affiché séparément. Les banques peuvent retenir des revenus, charges et règles différents.
- Taux : le baromètre embarqué est un instantané national hors assurance Empruntis daté du 04/12/2026, pas un barème de chaque banque ni une offre ferme. Il faut le mettre à jour manuellement. Les taux nominatifs et TAEG individualisés sont à saisir depuis les documents datés des banques/courtiers. Le classement automatique n’est pertinent que si les données comparées sont complètes et établies sur le même montant, la même durée et des garanties équivalentes.
- HCSF : le repère de 35 % inclut en principe l'assurance et la maturité de référence est de 25 ans, sous réserve des marges de flexibilité et cas prévus. L'indicateur de l'application est simplifié et ne reproduit pas l'analyse bancaire.
- TAEG : recopier les données de la FISE et de l'offre bancaire. Le taux d'usure est trimestriel : vérifier la valeur applicable auprès de la Banque de France.
- Frais d'acquisition : provision configurable, non calcul notarial exact. Le montant dépend notamment du neuf/ancien, du département, du prix et de la situation.
- Fiscalité locative : le rendement et le cash-flow sont des indicateurs avant impôt. Les régimes micro-foncier, réel, micro-BIC, LMNP/LMP, meublés de tourisme, prélèvements sociaux, amortissements et plus-values dépendent de la situation et des règles de l'année. Aucun impôt personnalisé n'est calculé.
- DPE, diagnostics et audit : le référentiel donne des points de vigilance, mais ne valide pas juridiquement un dossier. Les règles peuvent évoluer et comporter des exceptions.

## Sources de taux et sources officielles de départ

- Baromètre Empruntis, taux fixes nationaux hors assurance constatés le 04/12/2026 : https://www.empruntis.com/financement/taux-immobilier/barometre-national/
- Banque de France, série mensuelle des taux des nouveaux crédits à l’habitat : https://webstat.banque-france.fr/fr/catalogue/mir1/MIR1.M.FR.B.A22HR.A.R.A.2254U6.EUR.N


- HCSF : https://www.economie.gouv.fr/hcsf/mesures/mesure-relative-loctroi-de-credits-immobiliers
- Crédit immobilier et TAEG : https://www.economie.gouv.fr/particuliers/gerer-mon-argent/emprunter-et-sassurer/credit-immobilier-quelles-informations-la-banque-doit-elle-vous-fournir
- Taux d'usure : https://www.economie.gouv.fr/particuliers/gerer-mon-argent/emprunter-et-sassurer/pret-ce-quil-faut-savoir-sur-le-taux-dusure
- Audit énergétique : https://www.ecologie.gouv.fr/politiques-publiques/audit-energetique-reglementaire
- DPE : https://www.service-public.gouv.fr/particuliers/actualites/A14608
- Frais d'acquisition (simulateur ANIL) : https://www.service-public.gouv.fr/particuliers/vosdroits/R54267
- PTZ : https://www.service-public.gouv.fr/particuliers/vosdroits/F34966
- Fiscalité location nue : https://www.impots.gouv.fr/particulier/jinvestis-dans-la-location-nue
- Fiscalité location meublée : https://www.impots.gouv.fr/particulier/jinvestis-dans-la-location-meublee

Les liens ci-dessus sont des points de départ. Vérifier la version applicable à la date de la transaction auprès des organismes compétents.

## Structure

- index.html
- assets/css/styles.css
- assets/js/app.js
- assets/js/data.js


### Graphiques dynamiques

La page Financement affiche des graphiques générés localement (sans bibliothèque externe) : évolution du capital restant dû, répartition annuelle capital/intérêts, composition du coût du crédit, mensualités et coûts comparés des offres, et capacité mensuelle disponible/utilisée. Ils sont recalculés à chaque rendu après modification des hypothèses ou des offres. Les graphiques sont indicatifs et reflètent uniquement les données saisies.


### Lancement local

L'application charge désormais ses scripts JavaScript classiques dans l'ordre depuis `index.html`. Elle peut être ouverte directement en ouvrant `index.html` dans un navigateur moderne. Pour un comportement plus homogène du stockage local, il reste recommandé de lancer le serveur local depuis le dossier du projet :

```bash
python3 -m http.server 8000
```

Puis ouvrir `http://localhost:8000`. Aucun compte, backend ou service distant n'est nécessaire.
