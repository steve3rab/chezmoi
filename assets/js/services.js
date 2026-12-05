/* Services externes facultatifs : aucun appel sans action explicite de l'utilisateur. */
window.MaisonServices=(()=>{
 const NAVITIA="https://api.navitia.io/v1";
 const clean=value=>String(value||"").trim();
 const nextWeekdayDateTime=time=>{
  const [hh,mm]=String(time||"08:00").split(":").map(Number);
  const date=new Date();date.setHours(Number.isFinite(hh)?hh:8,Number.isFinite(mm)?mm:0,0,0);
  if(date.getDay()===0)date.setDate(date.getDate()+1);
  else if(date.getDay()===6)date.setDate(date.getDate()+2);
  else if(date.getTime()<=Date.now())date.setDate(date.getDate()+1);
  if(date.getDay()===0)date.setDate(date.getDate()+1);
  if(date.getDay()===6)date.setDate(date.getDate()+2);
  const pad=n=>String(n).padStart(2,"0");
  return date.getFullYear()+pad(date.getMonth()+1)+pad(date.getDate())+"T"+pad(date.getHours())+pad(date.getMinutes())+"00";
 };
 async function request(path,token){
  let response;
  try{response=await fetch(NAVITIA+path,{headers:{Authorization:token,Accept:"application/json"},mode:"cors",credentials:"omit"});}
  catch(error){throw new Error("Connexion à Navitia impossible depuis ce navigateur. Lance l’application sur http://localhost plutôt qu’en ouvrant directement le fichier.");}
  if(!response.ok){
   if(response.status===401||response.status===403)throw new Error("Clé Navitia refusée ou accès non autorisé.");
   if(response.status===429)throw new Error("Quota Navitia atteint. Réessaie plus tard.");
   throw new Error("Navitia a répondu avec une erreur HTTP "+response.status+".");
  }
  return response.json();
 }
 async function findPlace(query,token){
  const params=new URLSearchParams({q:clean(query),count:"5"});
  const data=await request("/coverage/fr-idf/places?"+params.toString(),token);
  const places=Array.isArray(data.places)?data.places:[];
  const exact=places.find(x=>["address","poi","stop_area"].includes(x.embedded_type));
  const place=exact||places[0];
  if(!place?.id)throw new Error("Adresse introuvable dans la couverture Île-de-France. Essaie une adresse plus précise.");
  return place;
 }
 async function transitRoute({origin,destination,token,departureTime}){
  if(!clean(token))throw new Error("Clé Navitia manquante.");
  const [from,to]=await Promise.all([findPlace(origin,token),findPlace(destination,token)]);
  const params=new URLSearchParams({from:from.id,to:to.id,datetime:nextWeekdayDateTime(departureTime),data_freshness:"realtime",count:"3"});
  const data=await request("/coverage/fr-idf/journeys?"+params.toString(),token);
  const journeys=(data.journeys||[]).filter(x=>Number.isFinite(Number(x.duration))).sort((a,b)=>a.duration-b.duration);
  if(!journeys.length)throw new Error("Aucun itinéraire en transports trouvé pour ces adresses et cet horaire.");
  const route=journeys[0];
  return {duration:Number(route.duration),transfers:Number(route.nb_transfers)||0,departure:route.departure_date_time||"",arrival:route.arrival_date_time||"",provider:"Navitia"};
 }

 async function geocodeAddress(query){
  const url="https://photon.komoot.io/api/?"+new URLSearchParams({q:clean(query),limit:"1",lang:"fr"});
  let response;try{response=await fetch(url,{headers:{Accept:"application/json"},mode:"cors",credentials:"omit"});}catch(error){throw new Error("Géocodage OpenStreetMap indisponible. Vérifie ta connexion Internet.");}
  if(!response.ok)throw new Error("Le service cartographique a répondu avec une erreur HTTP "+response.status+".");
  const data=await response.json(),coords=data.features?.[0]?.geometry?.coordinates;
  if(!Array.isArray(coords)||coords.length<2)throw new Error("Adresse introuvable. Essaie une adresse plus précise.");
  return {lon:Number(coords[0]),lat:Number(coords[1])};
 }
 async function carRoute({origin,destination}){
  const [from,to]=await Promise.all([geocodeAddress(origin),geocodeAddress(destination)]);
  const url="https://router.project-osrm.org/route/v1/driving/"+from.lon+","+from.lat+";"+to.lon+","+to.lat+"?overview=false&steps=false";
  let response;try{response=await fetch(url,{headers:{Accept:"application/json"},mode:"cors",credentials:"omit"});}catch(error){throw new Error("Calcul automobile indisponible. Ouvre l’itinéraire dans Google Maps.");}
  if(!response.ok)throw new Error("Le calculateur automobile a répondu avec une erreur HTTP "+response.status+".");
  const data=await response.json(),route=data.routes?.[0];
  if(!route||!Number.isFinite(Number(route.duration)))throw new Error("Aucun itinéraire automobile trouvé.");
  return {duration:Number(route.duration),distance:Number(route.distance),provider:"OpenStreetMap / OSRM",traffic:false};
 }
 async function pasteClipboard(){
  if(!navigator.clipboard?.readText)throw new Error("Le presse-papiers n’est pas disponible dans ce contexte.");
  return navigator.clipboard.readText();
 }
 return {transitRoute,carRoute,pasteClipboard};
})();