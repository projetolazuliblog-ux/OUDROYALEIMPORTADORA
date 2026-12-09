'use strict';
const menu=document.getElementById('menu-toggle');const nav=document.getElementById('main-nav');
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open);});
nav?.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>{menu.setAttribute('aria-expanded','false');nav.classList.remove('open');}));
const search=document.getElementById('brand-search');
if(search){
 const cards=[...document.querySelectorAll('.brands-section .brand-card')];const buttons=[...document.querySelectorAll('[data-filter]')];let selected='';
 const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
 const filter=()=>{const q=normalize(search.value);let total=0;cards.forEach(card=>{const show=(!selected||card.dataset.category===selected)&&(!q||normalize(card.dataset.name).includes(q));card.hidden=!show;if(show)total++;});buttons.forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.filter===selected)));document.getElementById('brand-count').textContent=total+(total===1?' marca encontrada':' marcas encontradas');document.getElementById('brand-empty').hidden=total!==0;};
 search.addEventListener('input',filter);buttons.forEach(button=>button.addEventListener('click',()=>{selected=button.dataset.filter;filter();}));document.getElementById('brand-reset').addEventListener('click',()=>{selected='';search.value='';filter();});filter();
}
