document.querySelectorAll('img[data-i]').forEach(i=>i.src=IMG[i.dataset.i]);
const top_=document.querySelector('.top'),burger=document.querySelector('.burger');
function route(){const k=location.hash.replace(/^#\/?/,'');if(k==='call'){document.getElementById('call').showModal();return}
const pages=[...document.querySelectorAll('.page')],t=pages.find(p=>p.dataset.p===k)||pages[0];pages.forEach(p=>p.hidden=p!==t);
document.querySelectorAll('nav a').forEach(a=>a.getAttribute('href')==='#/'+t.dataset.p?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
top_.classList.remove('open');burger.setAttribute('aria-expanded','false');scrollTo(0,0)}
addEventListener('hashchange',route);route();
burger.onclick=()=>burger.setAttribute('aria-expanded',top_.classList.toggle('open'));
document.getElementById('call').addEventListener('close',()=>history.back());
document.querySelectorAll('.tabs').forEach(g=>g.querySelectorAll('button').forEach(b=>b.onclick=()=>g.querySelectorAll('button').forEach(o=>{o.setAttribute('aria-pressed',o===b);document.getElementById(o.dataset.t).hidden=o!==b})));
document.querySelectorAll('input[name=neph]').forEach(r=>r.onchange=()=>{const q=document.getElementById('nephq'),non=r.value==='non';q.hidden=!non;q.querySelector('input').required=non});
document.querySelectorAll('form[data-mock]').forEach(f=>f.onsubmit=e=>{e.preventDefault();f.querySelector('[role=status]').textContent='Maquette : rien n’a été envoyé ni enregistré.'});
const contact=document.getElementById('contact'),lead=document.getElementById('lead');let pending,known=false;
document.addEventListener('click',e=>{const a=e.target.closest('a[download]');if(!a||known)return;e.preventDefault();pending=a;contact.showModal()});
lead.onsubmit=e=>{e.preventDefault();known=true;contact.close();pending.click()};
addEventListener('hashchange',()=>contact.close());
