const money=n=>Number.isFinite(n)?n.toLocaleString('fr-FR',{maximumFractionDigits:0})+' €':'—';
const ids=['loanPrice','notary','extraFees','works','deposit','rate','years','insurance'];
function val(id){return Math.max(0,Number(document.getElementById(id)?.value)||0);}
function calculateLoan(){
 const price=val('loanPrice'),notary=val('notary'),fees=val('extraFees'),works=val('works'),deposit=val('deposit');
 const total=price+notary+fees+works,capital=Math.max(0,total-deposit),annual=val('rate')/100,months=Math.max(1,Math.round(val('years')*12));
 const r=annual/12,monthly=r===0?capital/months:capital*r/(1-Math.pow(1+r,-months));
 const insurance=capital*val('insurance')/100/12;
 document.getElementById('projectTotal').textContent=money(total);
 document.getElementById('borrowed').textContent=money(capital);
 document.getElementById('monthly').textContent=money(monthly);
 document.getElementById('monthlyInsurance').textContent=money(insurance);
 document.getElementById('monthlyAll').textContent=money(monthly+insurance);
}
ids.forEach(id=>document.getElementById(id)?.addEventListener('input',calculateLoan));
calculateLoan();
const checklist=document.getElementById('checklist');
if(checklist){
 const checks=[...checklist.querySelectorAll('input[type="checkbox"]')],text=document.getElementById('progressText'),bar=document.getElementById('progressBar');
 function update(){const done=checks.filter(c=>c.checked).length;text.textContent=done+' / '+checks.length+' vérifications';bar.style.width=(done/checks.length*100)+'%';try{localStorage.setItem('palaiseau-checklist-v1',JSON.stringify(checks.map(c=>c.checked)));}catch(e){}}
 try{const saved=JSON.parse(localStorage.getItem('palaiseau-checklist-v1')||'null');if(Array.isArray(saved))checks.forEach((c,i)=>c.checked=Boolean(saved[i]));}catch(e){}
 checks.forEach(c=>c.addEventListener('change',update));update();
}
const workChecks=[...document.querySelectorAll('.work-check')];
const workCosts=[...document.querySelectorAll('.work-cost')];
function calculateSelectedWorks(){
 let total=0,count=0;
 workChecks.forEach(check=>{
  if(check.checked){const field=document.querySelector('[data-cost-for="'+check.dataset.cost+'"]');total+=Math.max(0,Number(field?.value)||0);count++;}
 });
 const totalNode=document.getElementById('worksSelectedTotal'),countNode=document.getElementById('worksSelectedCount'),loanWorks=document.getElementById('works');
 if(totalNode)totalNode.textContent=money(total);
 if(countNode)countNode.textContent=String(count);
 if(loanWorks){loanWorks.value=String(total);calculateLoan();}
}
[...workChecks,...workCosts].forEach(el=>el.addEventListener('input',calculateSelectedWorks));
calculateSelectedWorks();
