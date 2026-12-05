/* Services facultatifs utilisés localement : aucun appel réseau de trajet. */
window.MaisonServices=(()=>{
 async function pasteClipboard(){
  if(!navigator.clipboard?.readText)throw new Error("Le presse-papiers n’est pas disponible dans ce contexte.");
  return navigator.clipboard.readText();
 }
 return {pasteClipboard};
})();
