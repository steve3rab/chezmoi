const priceInput=document.querySelector('#price');
const carrezOutput=document.querySelector('#sqmCarrez');
const sellerOutput=document.querySelector('#sqmSeller');
function updatePrice(){const price=Number(priceInput.value);if(!price||price<0){carrezOutput.textContent='—';sellerOutput.textContent='—';return;}carrezOutput.textContent=(price/48).toLocaleString('fr-FR',{maximumFractionDigits:0})+' €/m²';sellerOutput.textContent=(price/58).toLocaleString('fr-FR',{maximumFractionDigits:0})+' €/m²';}
priceInput.addEventListener('input',updatePrice);
const checklist=document.querySelector('#checklist');
const checks=[...checklist.querySelectorAll('input[type="checkbox"]')];
const progressText=document.querySelector('#progressText');
const progressBar=document.querySelector('#progressBar');
function updateChecklist(){const done=checks.filter(c=>c.checked).length;progressText.textContent=done+' / '+checks.length+' documents vérifiés';progressBar.style.width=(done/checks.length*100)+'%';checks.forEach(c=>c.closest('label').classList.toggle('done',c.checked));try{localStorage.setItem('igny-checklist',JSON.stringify(checks.map(c=>c.checked)));}catch(e){}}
try{const saved=JSON.parse(localStorage.getItem('igny-checklist')||'null');if(Array.isArray(saved))checks.forEach((c,i)=>c.checked=Boolean(saved[i]));}catch(e){}
checks.forEach(c=>c.addEventListener('change',updateChecklist));updateChecklist();
document.querySelector('#copyMessage').addEventListener('click',async()=>{const text=document.querySelector('#sellerMessage').value;const status=document.querySelector('#copyStatus');try{await navigator.clipboard.writeText(text);status.textContent='Message copié.';}catch(e){const area=document.querySelector('#sellerMessage');area.select();status.textContent='Sélectionnez le texte puis copiez-le.';}});
document.querySelectorAll('.tabs a').forEach(link=>link.addEventListener('click',()=>{document.querySelectorAll('.tabs a').forEach(a=>a.removeAttribute('aria-current'));link.setAttribute('aria-current','location');}));