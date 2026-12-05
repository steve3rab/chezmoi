# Maison & Projet

Assistant immobilier personnel pour préparer un achat en France, comparer des biens et suivre les étapes du projet. L’application privilégie une interface simple : les informations essentielles sont mises en avant et les calculs sont réalisés automatiquement à partir des données renseignées.

## L’essentiel

La navigation principale se limite à trois espaces :

- **Mon projet** : vue d’ensemble du budget, de l’apport, de la capacité d’emprunt théorique, de la mensualité cible et des points de vigilance.
- **Mes biens** : ajout et comparaison des biens repérés, avec estimation du coût global et de la mensualité correspondante.
- **Mon suivi** : checklist du parcours d’achat et suivi de l’avancement.

Les paramètres et outils plus détaillés restent accessibles depuis les options avancées du tableau de bord.

## Calculs automatiques

À partir des informations saisies dans le projet et les fiches des biens, l’application estime notamment :

- le coût d’acquisition, en tenant compte des frais et travaux renseignés ;
- l’apport à mobiliser et le montant à emprunter ;
- la mensualité estimée, assurance comprise selon l’hypothèse choisie ;
- le taux d’effort indicatif et la capacité d’emprunt théorique ;
- le reste à vivre estimé après mensualité, crédits et charges courantes ;
- pour chaque bien, le crédit estimé augmenté des charges annuelles et de la taxe foncière mensualisées ;
- un classement indicatif des biens : priorité à ceux qui passent les repères de financement, puis au meilleur reste à vivre et au coût total le plus bas ;
- les intérêts et le coût estimé du crédit.

Les résultats du tableau de bord sont recalculés à partir des données locales du projet. La comparaison des biens privilégie la faisabilité selon les hypothèses, puis le reste à vivre estimé et le coût total : ce classement est une aide à la comparaison, pas une recommandation immobilière ni une validation de financement par une banque.

## Trajets domicile–travail

Dans les paramètres, renseigne les lieux de travail et l’heure habituelle de départ. Ajoute l’adresse précise de chaque logement. Les itinéraires s’ouvrent directement dans Google Maps, en transports en commun ou en voiture.

## Connexions aux services Internet

L’application reste statique et locale : aucun serveur applicatif ni compte Maison & Projet n’est nécessaire. Les appels externes sont déclenchés uniquement quand l’utilisateur clique sur un bouton. Pour permettre ces appels depuis le navigateur, lance l’application via un serveur HTTP local (par exemple `python3 -m http.server 8000` puis `http://localhost:8000`) plutôt que par double-clic sur le fichier : les navigateurs peuvent bloquer les requêtes réseau depuis une origine `file://`.

### Trajets domicile–travail : Google Maps en priorité

- Pour chaque personne, l’application propose deux liens directs : **Google Maps – Transports** et **Google Maps – Voiture**.
- Google Maps affiche l’itinéraire, les horaires et, selon les données disponibles, les conditions de circulation directement sur son site ou dans son application.
- Aucun compte Navitia, jeton API ni clé Google n’est nécessaire : l’application utilise les liens publics Google Maps Directions.
- Les adresses du logement et des lieux de travail sont transmises à Google lorsque tu ouvres un itinéraire. Tu peux modifier ou supprimer ces adresses dans les paramètres.
- L’application n’importe pas automatiquement les durées Google Maps dans son tableau de comparaison. Cela nécessiterait l’API Google Routes, une clé API et une configuration de facturation/quota distincte.

### Présélection géographique : Paris-Saclay, trajets et prix au m²

La recherche conserve un périmètre élargi autour de Paris-Saclay et du corridor du bus 4615 : Ballainvilliers, Champlan, Chilly-Mazarin, Clamart, Épinay-sur-Orge, Gometz-le-Châtel, La Ville-du-Bois, Les Ulis, Linas, Longjumeau, Marcoussis, Meudon, Montlhéry, Nozay, Saint-Aubin, Saulx-les-Chartreux, Vélizy-Villacoublay, Villebon-sur-Yvette, Villejust et Villiers-le-Bâcle.

Un second filtre écarte les communes dont le prix médian communal estimé dépasse **4 000 €/m²**. Selon les données DVF compilées par Radars.immo, les communes retirées sont : **Bièvres, Bures-sur-Yvette, Gif-sur-Yvette, Igny, Massy, Orsay, Palaiseau, Saclay, Vauhallan, Verrières-le-Buisson et Wissous**. Les autres communes ci-dessus restent dans la présélection. Les prix sont des repères communaux, pas des prix garantis pour chaque logement ; ils peuvent varier selon les sources, la période, le type de bien et le quartier.

La zone de trajets reste indicative : le bus 4615 relie Westfield Vélizy 2 à la gare de Massy-Palaiseau en environ 42 minutes et dessert notamment Meudon, Clamart, Bièvres, Igny et Massy. Les temps depuis les autres communes varient selon l’adresse, les correspondances, l’horaire et la circulation. La liste ne garantit donc pas les seuils de 50 minutes vers Vélizy et 20 minutes vers Massy. Utilise Google Maps aux heures de pointe pour valider chaque adresse.

Sources : [Radars.immo – prix immobilier par commune en Essonne](https://radars.immo/prix-immobilier/departement/essonne), [INSEE – Communauté Paris-Saclay](https://www.insee.fr/fr/metadonnees/geographie/intercommunalite/200056232-communaute-paris-saclay), [itinéraire et arrêts du bus 4615](https://paris-mobilites.fr/bus/4615).

### Leboncoin

Le parcours d’ajout est volontairement court : dans **Mes biens**, clique sur **Ajouter depuis un lien Leboncoin**, colle l’URL et enregistre. La fiche est créée immédiatement, sans remplir de formulaire ; les détails peuvent être complétés plus tard. Si tu copies aussi le texte de l’annonce, ouvre la partie facultative et colle-le : le prix, la surface, les pièces, les chambres, le DPE et la ville sont préremplis quand ils sont détectés.

Leboncoin ne fournit pas d’API publique de lecture librement utilisable et bloque généralement la lecture directe de ses pages depuis une application web locale. L’application n’effectue donc pas de scraping et ne prétend pas extraire automatiquement les informations à partir du seul lien. Le lien original est conservé et permet d’ouvrir l’annonce pour vérification.

## Outils disponibles

Les fonctions détaillées restent disponibles sans encombrer la navigation principale :

- **Comparateur de biens** : prix au m², pièces, chambres, surface, DPE, taxe foncière, charges, travaux, frais d’agence et coût d’acquisition estimé.
- **Prospection** : critères de recherche enregistrés, lien vers une recherche Leboncoin, ajout manuel d’annonces, notes et suivi de leur statut.
- **Financement** : simulation de crédit, échéancier mensuel et récapitulatif annuel, comparaison des propositions de banques et courtiers, graphiques dynamiques.
- **Investissement locatif** : rendement brut, rendement simplifié après charges renseignées et cash-flow avant impôt.
- **Suivi du parcours** : étapes d’achat, checklist personnalisable et suivi de vente/revente.
- **Informations pratiques** : repères sur le crédit, le DPE, les diagnostics, le PTZ, les frais d’acquisition et la fiscalité locative.
- **Sauvegarde** : export et import des données au format JSON.

Les critères de recherche initiaux privilégient un budget de 120 000 à 280 000 €, au moins deux chambres et Palaiseau et ses communes voisines. Ils peuvent être adaptés dans l’application.

## Parcours d’achat : de Leboncoin à la remise des clés

Voici le chemin conseillé pour utiliser l’application, étape par étape.

### 1. Préparer le budget du foyer

Dans **Mon projet**, ouvre les hypothèses de financement et renseigne les montants du foyer :

- **Revenus nets mensuels avant impôt** : saisis le montant net avant prélèvement à la source (souvent appelé « net à payer avant impôt » sur la fiche de paie), et surtout pas le salaire brut. Additionne les revenus nets mensuels des personnes qui emprunteront ensemble. Le champ représente le total du foyer : l’application ne crée pas encore une fiche de salaire séparée par personne. Pour les revenus variables ou primes, utilise une moyenne prudente et vérifie ce que la banque acceptera de retenir.
- **Charges mensuelles hors crédits** : indique les dépenses régulières du foyer qui ne sont pas des remboursements de prêts, par exemple loyer actuel, énergie, eau, assurances, téléphones, transports, pensions alimentaires et dépenses récurrentes. Ce montant sert à estimer le reste à vivre après le futur prêt.
- **Mensualités des crédits actuels** : indique séparément le total des remboursements de prêts déjà en cours pour les emprunteurs (auto, consommation, étudiant, immobilier, etc.). Ne les ajoute pas une deuxième fois aux charges hors crédits.
- **Autres revenus mensuels stables retenus par la banque** : facultatif. Ajoute ici uniquement les revenus réguliers et justifiables (par exemple certains revenus locatifs ou pensions), en montant mensuel prudent après la décote que la banque pourrait appliquer. Les salaires des co-emprunteurs restent cumulés dans le champ principal.
- **Loyer qui continuera après l’achat** : renseigne-le si vous restez locataires, par exemple si le nouveau bien est destiné à un autre usage ou si le déménagement est différé. S’il disparaît à l’achat, laisse 0.
- **Épargne disponible** et **apport mobilisé** : distingue l’épargne totale de la somme que vous souhaitez consacrer à l’achat.
- **Durée, taux et assurance** : utilise des hypothèses prudentes, puis remplace-les par les conditions communiquées par les banques.

Le tableau de bord estime alors la mensualité cible et la capacité d’emprunt théorique à partir des revenus nets cumulés, des autres revenus stables retenus, des mensualités de crédits déclarées et d’un éventuel loyer maintenu après l’achat. Les charges courantes hors crédits servent à apprécier le **reste à vivre** : elles ne sont pas soustraites une seconde fois dans le calcul simplifié du seuil de 35 %, qui porte principalement sur les charges de remboursement de crédits (assurance emprunteur comprise) rapportées aux revenus retenus. La banque examine aussi le reste à vivre et la situation globale du foyer. Pour une estimation après achat, ne compte pas dans les dépenses les frais actuels qui disparaîtront réellement après le déménagement (par exemple le loyer si tu quittes ton logement), mais conserve les dépenses qui continueront. Les charges annuelles et la taxe foncière propres à chaque annonce sont ajoutées, au prorata mensuel, dans sa comparaison. Vérifie que les revenus sont stables, justifiables et bien pris en compte par la banque : tous les types de revenus ne sont pas retenus de la même façon.

### 2. Rechercher un logement sur Leboncoin

1. Ouvre Leboncoin depuis le bouton de recherche de l’application ou directement sur [leboncoin.fr](https://www.leboncoin.fr/).
2. Choisis la catégorie **Ventes immobilières**, puis le type de logement.
3. Renseigne les communes, le budget maximum, le nombre de chambres et les autres critères souhaités.
4. Consulte les annonces et repère celles qui semblent correspondre au projet.
5. Ouvre une annonce intéressante et copie son texte : titre, prix, ville, surface, pièces, description et caractéristiques disponibles.
6. Dans **Mes biens**, choisis **Importer une annonce** puis colle le texte copié.
7. Lance **Analyser et préremplir**. L’application tente d’identifier les informations présentes dans le texte.
8. Contrôle et corrige chaque champ, notamment le prix, la surface, le nombre de chambres, la ville, le DPE et les charges. Ajoute le lien de l’annonce et tes notes, puis enregistre.

Tu peux aussi utiliser **Saisie manuelle** si le texte de l’annonce est incomplet ou mal reconnu. L’application ne récupère pas automatiquement les annonces depuis Leboncoin : cette étape de copie et de vérification est volontaire.

### 3. Comparer les biens et vérifier le budget

Pour chaque annonce enregistrée, complète si possible les frais d’agence à charge acquéreur, les travaux estimés, la taxe foncière, les charges et le DPE. Le tableau de bord calcule une estimation du coût d’achat et de la mensualité associée, puis indique si le bien semble entrer dans l’enveloppe définie.

Avant de retenir un bien, vérifie les informations dans l’annonce et demande les justificatifs au vendeur ou à l’agence. Les charges, travaux et frais estimés ne sont pas nécessairement exhaustifs.

### 4. Organiser une visite et approfondir les vérifications

Quand un bien mérite d’être étudié, fais évoluer son statut dans sa fiche et ajoute la date de visite dans **Mon suivi**. Pendant la visite, note notamment :

- l’état général, les travaux visibles et les éventuels signes d’humidité ;
- le chauffage, l’isolation, les fenêtres et les installations ;
- le DPE et les diagnostics disponibles ;
- les charges de copropriété, les procès-verbaux d’assemblée générale et les travaux votés, si le logement est en copropriété ;
- la taxe foncière, les nuisances, les transports et les règles d’urbanisme utiles.

Ajoute les observations et les devis éventuels à la fiche du bien. Mets à jour le montant des travaux pour recalculer le budget.

### 5. Faire une offre et consulter les banques

Si le bien reste adapté après les vérifications, consigne le statut **Offre faite** et garde une trace du prix proposé et des échanges dans tes notes.

Contacte plusieurs banques ou courtiers. Dans les outils de financement, saisis chaque proposition avec son taux, son TAEG si disponible, son assurance, sa durée et ses frais. Compare le coût total et la mensualité, pas uniquement le taux nominal. Demande une simulation écrite et vérifie les conditions de l’assurance et de la garantie.

La capacité affichée par l’application est indicative : seule l’étude du dossier par un établissement prêteur permet de connaître le montant réellement finançable.

### 6. Compromis, financement et signature

Après acceptation de l’offre, suis les étapes et échéances dans **Mon suivi**. Transmets les documents demandés au notaire et à la banque, respecte les délais prévus au compromis et vérifie les conditions suspensives, notamment celle relative à l’obtention du prêt.

Avant la signature définitive, relis les documents avec le notaire, vérifie le montant des fonds à verser, organise l’assurance habitation et prépare la remise des clés.

### 7. Sauvegarder le projet

Les modifications sont conservées dans le navigateur. Télécharge régulièrement une sauvegarde JSON depuis les paramètres et conserve-la dans un emplacement sûr. Le fichier peut être réimporté pour restaurer le projet.

## Démarrer

Aucune installation de dépendance ni compilation n’est nécessaire.

1. Télécharger le dépôt et décompresser l’archive.
2. Ouvrir le dossier du projet.
3. Lancer l’application en ouvrant `index.html` dans un navigateur moderne.

Pour un fonctionnement local plus homogène, il est recommandé de lancer un petit serveur depuis la racine du projet :

```bash
python3 -m http.server 8000
```

Puis ouvrir [http://localhost:8000](http://localhost:8000).

## Données et confidentialité

- Les données du projet sont enregistrées automatiquement dans le `localStorage` du navigateur après les modifications. L’application signale maintenant si ce stockage est indisponible ou saturé ; dans ce cas, les changements ne sont pas garantis après fermeture de la page et il faut exporter un fichier JSON.
- La rubrique de sauvegarde affiche la date du dernier enregistrement automatique et de la dernière copie JSON exportée, avec un rappel si aucune copie n’existe ou si elle date de plus de sept jours.
- L’export télécharge un fichier JSON daté. Avant une restauration ou une réinitialisation, l’application tente de télécharger une copie de sécurité des données présentes. La restauration vérifie la structure du fichier, limite sa taille à 10 Mo et conserve les données précédentes si l’écriture du nouvel état échoue.
- Aucun compte, backend, synchronisation ou sauvegarde distante n’est requis.
- Les données ne sont pas automatiquement partagées entre appareils ou navigateurs.
- Télécharger régulièrement une **sauvegarde JSON** et conserver ce fichier ailleurs que sur l’appareil si possible. La sauvegarde automatique du navigateur ne protège pas contre la suppression des données du navigateur ou la panne de l’appareil.
- Éviter d’enregistrer des documents ou informations sensibles dans l’application.

L’application fonctionne localement. Les calculs sont automatiques, mais les informations externes ne sont pas récupérées en permanence : les annonces doivent être ajoutées ou importées manuellement, et les offres bancaires doivent être renseignées à partir des propositions réellement reçues. Le lien Leboncoin permet d’ouvrir le site ; il ne constitue pas une connexion automatique à son compte ou à ses annonces.

## Robustesse et gestion des erreurs

- Au démarrage, les données locales et les anciennes versions sont lues avec contrôle des erreurs JSON. Les structures manquantes ou mal formées sont complétées à partir des valeurs par défaut ; les listes sont filtrées pour éviter qu’un élément invalide bloque l’affichage.
- Une erreur de rendu affiche un écran de récupération au lieu de laisser l’application entièrement vide. Les erreurs JavaScript et les promesses rejetées sont consignées dans la console du navigateur.
- Les formulaires vérifient les contraintes HTML (champs obligatoires, nombres positifs et bornes déclarées) et affichent un message si l’enregistrement échoue.
- L’import JSON refuse les fichiers de plus de 10 Mo, les JSON illisibles et les structures sans données de biens et de financement. Une copie de secours est créée avant de remplacer les données.
- Les échecs de stockage local et d’export sont signalés. Si le navigateur est en mode privé strict, si le stockage est désactivé ou si son quota est atteint, utiliser l’export JSON et vérifier le téléchargement.
- Les opérations locales restent dépendantes du navigateur et de l’appareil : aucune sauvegarde logicielle ne peut garantir la récupération après une panne ou la suppression des données.

## Méthodes et limites des estimations

- **Mensualité et amortissement** : simulation à taux nominal constant. L’assurance est estimée à partir du taux annuel renseigné et du capital initial.
- **Capacité d’emprunt** : estimation inspirée des règles HCSF : plafond de taux d’effort de 35 % en principe, assurance emprunteur comprise, diminué des mensualités des autres crédits et d’un éventuel loyer qui continuerait après l’achat. Le calcul utilise les salaires nets cumulés et les autres revenus stables que vous indiquez comme retenus par la banque. La durée est limitée à 25 ans dans le cas général ; certaines opérations avec jouissance différée peuvent relever d’un cadre spécifique jusqu’à 27 ans. Les banques disposent d’une marge de flexibilité encadrée et peuvent refuser un dossier même sous ces seuils. Les charges courantes hors crédits ne sont pas intégrées à ce ratio : elles sont déduites séparément pour estimer le reste à vivre. Pour chaque bien, la comparaison ajoute aussi les charges annuelles et la taxe foncière divisées par douze. Les dépenses de chauffage, énergie, assurance habitation, entretien et transport doivent être renseignées dans les charges courantes si elles sont pertinentes. Les banques peuvent appliquer des règles et retenir des revenus ou charges différents. Le classement des biens ne peut pas mesurer automatiquement la qualité du quartier, le bruit, l’état réel du bâtiment, les risques juridiques ou la qualité des travaux : ces éléments doivent être vérifiés pendant les visites et auprès des professionnels.
- **PTZ** : estimation simplifiée, sans reproduction de tous les cas d’éligibilité ni des différés et modalités contractuels.
- **Comparaison des offres** : le classement dépend de la qualité et de l’homogénéité des informations saisies (montant, durée, assurance, garanties et frais).
- **Frais d’acquisition** : provision estimative configurable, et non calcul notarial exact.
- **Investissement locatif** : rendements et cash-flow indicatifs avant impôt ; aucune fiscalité personnalisée n’est calculée.
- **Réglementation** : les informations sont des repères. Vérifier les règles applicables à la date de la transaction auprès des organismes compétents.

Les simulations ne remplacent ni une offre de prêt, ni un conseil notarial, fiscal ou juridique.

## Repères de taux intégrés

Les taux affichés sont des repères de marché datés, pas des taux garantis ni des barèmes individualisés de banques. Les banques françaises ne publient pas un tarif ferme et universel : le taux dépend notamment du profil, de l’apport, des revenus, de la durée, de la région et de la négociation. Il serait trompeur d’afficher un taux prétendument propre à chaque banque sans offre vérifiable. Les offres réelles doivent être saisies dans le comparateur et comparées sur leur TAEG, assurance, garantie et frais.

- [CAFPI – baromètre des taux de décembre 2026](https://www.cafpi.fr/credit-immobilier/barometre-taux/actualites-taux-credit-immobilier-decembre-2026) — taux moyens observés sur les dossiers acceptés : 3,59 % sur 15 ans, 3,78 % sur 20 ans et 3,88 % sur 25 ans (instantané du 05/12/2026). Ces taux ne sont pas des offres garanties.
- [Meilleurtaux – baromètre de décembre 2026](https://www.meilleurtaux.com/credit-immobilier/barometre-des-taux.html) — second repère de marché, avec des taux moyens négociés et des écarts selon le profil.
- [Banque de France – taux des nouveaux crédits à l’habitat](https://webstat.banque-france.fr/fr/catalogue/mir1/MIR1.M.FR.B.A22HR.A.R.A.2254U6.EUR.N).

## Sources officielles utiles

- [HCSF – encadrement du crédit immobilier](https://www.economie.gouv.fr/hcsf/mesures/mesure-relative-loctroi-de-credits-immobiliers)
- [Crédit immobilier : informations à fournir par la banque](https://www.economie.gouv.fr/particuliers/gerer-mon-argent/emprunter-et-sassurer/credit-immobilier-quelles-informations-la-banque-doit-elle-vous-fournir)
- [Taux d’usure](https://www.economie.gouv.fr/particuliers/gerer-mon-argent/emprunter-et-sassurer/pret-ce-quil-faut-savoir-sur-le-taux-dusure)
- [Audit énergétique réglementaire](https://www.ecologie.gouv.fr/politiques-publiques/audit-energetique-reglementaire)
- [DPE](https://www.service-public.gouv.fr/particuliers/actualites/A14608)
- [Frais d’acquisition – simulateur](https://www.service-public.gouv.fr/particuliers/vosdroits/R54267)
- [Prêt à taux zéro](https://www.service-public.gouv.fr/particuliers/vosdroits/F34966)
- [Fiscalité de la location nue](https://www.impots.gouv.fr/particulier/jinvestis-dans-la-location-nue)
- [Fiscalité de la location meublée](https://www.impots.gouv.fr/particulier/jinvestis-dans-la-location-meublee)

## Structure du projet

```text
index.html
assets/
  css/
    styles.css
  js/
    app.js
    data.js
README.md
```

L’application utilise HTML, CSS et JavaScript natifs, sans bibliothèque externe obligatoire. Son petit système de composants UI réutilisables (cartes, boutons, badges, alertes et champs) et ses variables de design sont définis dans le projet : aucun CDN ni téléchargement de framework n’est nécessaire. Cette approche garde un rendu cohérent tout en permettant une utilisation hors ligne.
