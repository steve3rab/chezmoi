const initial={
 activePropertyId:"sample1",
 search:{minPrice:120000,maxPrice:209999,minBedrooms:2,preferredAreas:"Palaiseau, Massy, Igny, Villebon-sur-Yvette, Orsay",url:""},
 marketRates:{source:"CAFPI (moyennes) + Meilleurtaux (taux excellents)",asOf:"2026-12-05",url:"https://www.cafpi.fr/credit-immobilier/barometre-taux/actualites-taux-credit-immobilier-decembre-2026",rows:[{years:15,market:3.59,best:3.35},{years:20,market:3.78,best:3.45},{years:25,market:3.88,best:3.55}]},
 settings:{buyerType:"principal",propertyType:"ancien",department:"",workplace1:"Westfield Vélizy, Vélizy-Villacoublay, France",workplace2:"Gare de Massy-Palaiseau, Massy, France",commuteTime:"08:00",notaryRate:7.8,brokerFee:1500,bankFee:1000,guaranteeFee:2500,ptz:0,ptzYears:20},
 finances:{savings:45000,income:5200,otherIncome:0,expenses:1850,debt:250,rentAfterPurchase:0,deposit:35000,target:209999,monthlyTarget:900,rate:3.88,insurance:.30,years:25,works:5000,agency:0},
 properties:[
 {id:"sample1",title:"Appartement exemple",city:"Ville à renseigner",kind:"Appartement",propertyType:"ancien",rooms:3,area:65,price:265000,dpe:"D",year:1990,charges:1800,tax:1100,works:5000,rent:0,url:"",status:"À étudier",notes:"Annonce fictive : remplacez ces valeurs."},
 {id:"sample2",title:"Maison exemple",city:"Ville à renseigner",kind:"Maison",propertyType:"ancien",rooms:4,area:92,price:310000,dpe:"E",year:1980,charges:0,tax:1450,works:18000,rent:0,url:"",status:"Repéré",notes:"Annonce fictive : remplacez ces valeurs."}],
 offers:[],visits:[],notes:"",
 saleTasks:[
 ["Préparer le bien","Estimer le prix de vente et comparer les biens similaires","Faire réaliser plusieurs avis de valeur et fixer un prix net vendeur"],
 ["Préparer le bien","Rassembler titre de propriété, plans et factures","Réunir les justificatifs de travaux, garanties et documents utiles"],
 ["Diagnostics","Commander les diagnostics obligatoires","DPE, ERP, amiante, plomb, gaz, électricité, termites, assainissement selon le bien"],
 ["Copropriété","Demander les documents au syndic","Pré-état daté, règlement, PV d’assemblée générale, charges et travaux"],
 ["Commercialisation","Choisir mandat et stratégie de diffusion","Comparer mandat simple ou exclusif, honoraires et durée"],
 ["Offre","Étudier l’offre et la solvabilité de l’acquéreur","Vérifier prix, financement, conditions suspensives et calendrier"],
 ["Avant-contrat","Transmettre les pièces au notaire","Vérifier clauses, délais, séquestre et conditions suspensives"],
 ["Entre compromis et acte","Répondre aux demandes et organiser les visites techniques","Suivre prêt, droit de préemption, diagnostics et pièces complémentaires"],
 ["Signature","Préparer la signature et le décompte vendeur","Confirmer remboursement du prêt, mainlevée éventuelle, prorata et frais"],
 ["Après la vente","Remettre les clés et clôturer les contrats","Relever compteurs, résilier assurances/énergie et conserver l’acte"]
 ].map((x,i)=>({id:"sale"+i,group:x[0],title:x[1],detail:x[2],done:false,date:""})),
 tasks:[
 ["Projet","Définir le budget global et l’apport","Inclure frais, travaux, garantie et marge de sécurité"],
 ["Financement","Comparer au moins trois banques ou courtiers","Comparer le TAEG et le coût total, pas seulement le taux nominal"],
 ["Financement","Vérifier assurance et garanties","Quotités, exclusions, franchises, délégation et caution/hypothèque"],
 ["Recherche","Vérifier le DPE et sa date","Contrôler le numéro ADEME et la validité"],
 ["Recherche","Obtenir le dossier de diagnostics techniques","Amiante, plomb, gaz, électricité, termites, ERP, assainissement selon le cas"],
 ["Copropriété","Lire les PV d’assemblée générale et les charges","Vérifier travaux votés, impayés, fonds travaux et règlement"],
 ["Offre","Vérifier les documents et la situation urbanistique","Servitudes, autorisations, conformité et risques"],
 ["Offre","Prévoir les conditions suspensives","Notamment l’obtention du prêt et les délais adaptés"],
 ["Compromis","Vérifier le délai de rétractation et les annexes","Le notaire confirme les délais et pièces applicables"],
 ["Signature","Préparer le rendez-vous notaire","Relire le projet d’acte et organiser les fonds"]
 ].map((x,i)=>({id:"task"+i,group:x[0],title:x[1],detail:x[2],done:false}))
};