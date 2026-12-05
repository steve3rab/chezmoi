export const initial={
 activePropertyId:"sample1",
 search:{minPrice:120000,maxPrice:280000,minBedrooms:2,preferredAreas:"Palaiseau, Massy, Igny, Villebon-sur-Yvette, Orsay",url:""},
 settings:{buyerType:"principal",propertyType:"ancien",department:"",notaryRate:7.8,brokerFee:1500,bankFee:1000,guaranteeFee:2500,ptz:0,ptzYears:20},
 finances:{savings:45000,income:5200,expenses:1850,debt:250,deposit:35000,target:280000,rate:3.5,insurance:.30,years:25,works:5000,agency:0},
 properties:[
 {id:"sample1",title:"Appartement exemple",city:"Ville à renseigner",kind:"Appartement",propertyType:"ancien",rooms:3,area:65,price:265000,dpe:"D",year:1990,charges:1800,tax:1100,works:5000,rent:0,url:"",status:"À étudier",notes:"Annonce fictive : remplacez ces valeurs."},
 {id:"sample2",title:"Maison exemple",city:"Ville à renseigner",kind:"Maison",propertyType:"ancien",rooms:4,area:92,price:310000,dpe:"E",year:1980,charges:0,tax:1450,works:18000,rent:0,url:"",status:"Repéré",notes:"Annonce fictive : remplacez ces valeurs."}],
 offers:[],visits:[],notes:"",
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