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
- les intérêts et le coût estimé du crédit ;
- l’adéquation d’un bien avec la mensualité cible (« dans l’enveloppe » ou « à revoir »).

Les résultats du tableau de bord sont recalculés à partir des données locales du projet. Il s’agit d’estimations d’aide à la décision, pas d’une validation de financement par une banque.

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

- Les données du projet sont enregistrées automatiquement dans le `localStorage` du navigateur après les modifications.
- La rubrique de sauvegarde affiche la date du dernier enregistrement automatique et de la dernière copie JSON exportée, avec un rappel si aucune copie n’existe ou si elle date de plus de sept jours.
- L’export télécharge un fichier JSON daté. Avant une restauration ou une réinitialisation, l’application télécharge une copie de sécurité des données présentes.
- Aucun compte, backend, synchronisation ou sauvegarde distante n’est requis.
- Les données ne sont pas automatiquement partagées entre appareils ou navigateurs.
- Télécharger régulièrement une **sauvegarde JSON** et conserver ce fichier ailleurs que sur l’appareil si possible. La sauvegarde automatique du navigateur ne protège pas contre la suppression des données du navigateur ou la panne de l’appareil.
- Éviter d’enregistrer des documents ou informations sensibles dans l’application.

L’application fonctionne localement. Les calculs sont automatiques, mais les informations externes ne sont pas récupérées en permanence : les annonces doivent être ajoutées ou importées manuellement, et les offres bancaires doivent être renseignées à partir des propositions réellement reçues. Le lien Leboncoin permet d’ouvrir le site ; il ne constitue pas une connexion automatique à son compte ou à ses annonces.

## Méthodes et limites des estimations

- **Mensualité et amortissement** : simulation à taux nominal constant. L’assurance est estimée à partir du taux annuel renseigné et du capital initial.
- **Capacité d’emprunt** : estimation simplifiée fondée sur 35 % des revenus mensuels diminués des mensualités de crédits existants. Les banques peuvent appliquer des règles et retenir des revenus ou charges différents.
- **PTZ** : estimation simplifiée, sans reproduction de tous les cas d’éligibilité ni des différés et modalités contractuels.
- **Comparaison des offres** : le classement dépend de la qualité et de l’homogénéité des informations saisies (montant, durée, assurance, garanties et frais).
- **Frais d’acquisition** : provision estimative configurable, et non calcul notarial exact.
- **Investissement locatif** : rendements et cash-flow indicatifs avant impôt ; aucune fiscalité personnalisée n’est calculée.
- **Réglementation** : les informations sont des repères. Vérifier les règles applicables à la date de la transaction auprès des organismes compétents.

Les simulations ne remplacent ni une offre de prêt, ni un conseil notarial, fiscal ou juridique.

## Repères de taux intégrés

Les taux affichés sont des repères de marché datés, pas des taux garantis ni des barèmes individualisés de banques. Ils doivent être actualisés et comparés aux offres écrites reçues.

- [Baromètre national Empruntis](https://www.empruntis.com/financement/taux-immobilier/barometre-national/) — instantané intégré daté du 04/12/2026.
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

L’application utilise HTML, CSS et JavaScript natifs, sans bibliothèque externe obligatoire.
