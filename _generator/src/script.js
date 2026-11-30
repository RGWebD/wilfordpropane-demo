(()=>{const d=document,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,$=(s,c=d)=>c.querySelector(s),$$=(s,c=d)=>[...c.querySelectorAll(s)];
/* live status, America/New_York, Mon–Fri 8–5 */
const H={1:[480,1020],2:[480,1020],3:[480,1020],4:[480,1020],5:[480,1020]},DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function etNow(t=new Date()){const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(t).map(x=>[x.type,x.value]));return{day:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday),min:(+p.hour%24)*60+ +p.minute}}
function status(){const n=etNow(),h=H[n.day];let st,t;
 if(h&&n.min>=h[0]&&n.min<h[1]){st='open';t='Open now · until 5 PM'}
 else if(h&&n.min<h[0]){st='closed';t='Closed · opens today at 8 AM'}
 else{let k=1;while(!H[(n.day+k)%7])k++;st='closed';t='Closed · opens '+(k===1?'tomorrow':DN[(n.day+k)%7])+' at 8 AM'}
 $$('[data-status]').forEach(s=>{s.classList.remove('open','closed');s.classList.add(st);s.querySelector('span').textContent=t});
 $$('.hours tr').forEach(r=>r.classList.toggle('today',+r.dataset.d===n.day))}
status();setInterval(status,60000);
/* header, progress, mobile bar */
const hdr=$('.hdr'),mbar=$('.mbar'),prog=$('.progress');let tk=false;
function onScroll(){const y=scrollY,h=d.documentElement.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('solid',y>40);mbar&&mbar.classList.toggle('show',y>innerHeight*.6);prog&&prog.style.setProperty('--p',h>0?(y/h).toFixed(4):0);d.documentElement.style.setProperty('--p',h>0?(y/h).toFixed(3):0);tl();tk=false}
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onScroll)}},{passive:true});
/* mobile nav */
const bg=$('.burger'),mn=$('.mnav');
function setNav(o){bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');mn.classList.toggle('open',o);mn.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':''}
bg&&bg.addEventListener('click',()=>setNav(bg.getAttribute('aria-expanded')!=='true'));
mn&&$$('a',mn).forEach(a=>a.addEventListener('click',()=>setNav(false)));
d.addEventListener('keydown',e=>{if(e.key==='Escape'&&mn&&mn.classList.contains('open'))setNav(false)});
/* split headings */
$$('.split-h').forEach(h=>{if(h.dataset.done)return;h.dataset.done=1;let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=d.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.appendChild(d.createTextNode(w));return}const o=d.createElement('span');o.className='w';const s=d.createElement('span');s.style.setProperty('--wi',i++);s.textContent=w;o.appendChild(s);f.appendChild(o)});c.replaceWith(f)}else if(c.nodeType===1&&c.tagName!=='BR')walk(c)})};walk(h)});
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
$$('[data-r],.stagger,.split-h,.gauge,.steps').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* gauge counters */
function count(el){const v=+el.dataset.v,suf=el.dataset.suf||'',from=+(el.dataset.from||0);if(RM){el.textContent=v+suf;return}const t0=performance.now(),D=1800;(function f(t){const k=Math.min(1,(t-t0)/D),e=1-Math.pow(1-k,3);el.textContent=Math.round(from+(v-from)*e)+suf;if(k<1)requestAnimationFrame(f);else el.textContent=v+suf})(t0)}
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){count(e.target);cio.unobserve(e.target)}}),{threshold:.4});
$$('[data-count]').forEach(c=>cio.observe(c));
/* hero + pilot-light intro */
const hero=$('.hero'),veil=$('.veil');
function go(){hero&&hero.classList.add('go')}
if(veil){let seen=false;try{seen=sessionStorage.getItem('wpg-pilot')==='1';sessionStorage.setItem('wpg-pilot','1')}catch(e){}
 const done=()=>{veil.classList.add('gone');go()};
 if(RM||seen){veil.classList.add('gone');go()}
 else{veil.addEventListener('click',done);d.addEventListener('keydown',e=>{if(e.key==='Escape')done()},{once:true});
  setTimeout(()=>veil.classList.add('click'),250);setTimeout(()=>veil.classList.add('lit'),1000);setTimeout(done,2300)}}
else if(hero)go();
$$('.phero').forEach(p=>p.classList.add('go'));
/* timeline pipe */
const tlEl=$('.tl');function tl(){if(!tlEl)return;const r=tlEl.getBoundingClientRect(),p=Math.max(0,Math.min(1,(innerHeight*.62-r.top)/r.height));tlEl.style.setProperty('--tp',RM?1:p.toFixed(3));$$('.tli',tlEl).forEach(li=>{if(li.getBoundingClientRect().top<innerHeight*.66||RM)li.classList.add('lit')})}
onScroll();
/* tilt cards */
if(!RM&&matchMedia('(hover:hover)').matches){$$('[data-tilt]').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*6}deg) rotateX(${-y*6}deg) translateY(-4px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
 $$('.btn').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.12}px,${(e.clientY-r.top-r.height/2)*.2}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')})}
/* reviews carousel */
$$('.car').forEach(car=>{const tr=$('.track',car),sl=$$('.slide',car),dots=$('.dots',car);let i=0,tm;
 sl.forEach((s,k)=>{const b=d.createElement('button');b.type='button';b.setAttribute('aria-label','Review '+(k+1));b.addEventListener('click',()=>{to(k);rs()});dots.appendChild(b)});
 function to(k){i=(k+sl.length)%sl.length;tr.style.transform=`translateX(${-100*i}%)`;$$('button',dots).forEach((b,j)=>b.setAttribute('aria-current',j===i));sl.forEach((s,j)=>s.setAttribute('aria-hidden',j!==i))}
 function rs(){clearInterval(tm);if(!RM)tm=setInterval(()=>to(i+1),6500)}
 $('.pv',car).addEventListener('click',()=>{to(i-1);rs()});$('.nx',car).addEventListener('click',()=>{to(i+1);rs()});
 car.addEventListener('mouseenter',()=>clearInterval(tm));car.addEventListener('mouseleave',rs);car.addEventListener('focusin',()=>clearInterval(tm));car.addEventListener('focusout',rs);
 let sx=null;car.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});car.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40){to(i+(dx<0?1:-1));rs()}sx=null});
 to(0);rs()});
/* FAQ search */
const fs=$('#fsearch');if(fs){const items=$$('.faq details'),em=$('.empty');items.forEach(x=>{x.dataset.q=$('summary',x).innerHTML;x.dataset.a=$('p',x).innerHTML});
 const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 fs.addEventListener('input',()=>{const q=fs.value.trim();let n=0;const re=q?new RegExp('('+esc(q)+')','gi'):null;
  items.forEach(x=>{const s=$('summary',x),p=$('p',x);s.innerHTML=x.dataset.q;p.innerHTML=x.dataset.a;const hit=!q||(s.textContent+' '+p.textContent).toLowerCase().includes(q.toLowerCase());x.hidden=!hit;if(hit)n++;if(q&&hit){s.innerHTML=s.innerHTML.replace(re,'<mark>$1</mark>');p.innerHTML=p.innerHTML.replace(re,'<mark>$1</mark>');x.open=true}else if(!q)x.open=false});
  $$('.fgroup').forEach(g=>g.hidden=!$$('details',g).some(x=>!x.hidden));em.hidden=n>0})}
/* request form: tank gauge + pre-filled text */
const fm=$('#req');if(fm){const rg=$('#tank',fm),out=$('#tankout',fm),nd=$('.nd2',fm);
 const upd=()=>{const v=+rg.value;out.textContent=v?v+'%':'Not sure';nd.style.transform=`rotate(${-90+180*v/100}deg)`};rg.addEventListener('input',upd);upd();
 function msg(){const g=n=>(fm.elements[n]&&fm.elements[n].value||'').trim(),r=n=>{const c=fm.querySelector(`input[name="${n}"]:checked`);return c?c.value:''};
  const L=['Hi Wilford Propane, this is '+g('name')+'.','Request: '+r('need')];
  if(g('addr'))L.push('Address: '+g('addr'));if(r('own'))L.push('Tank: '+r('own'));if(+rg.value)L.push('Tank gauge reads about '+rg.value+'%');if(g('when'))L.push('Best time to reach me: '+g('when'));if(g('msg'))L.push(g('msg'));L.push('Call back at '+g('phone')+'. (Sent from the website request form.)');return L.join('\n')}
 function ok(){const er=$('.err',fm);if(!g2('name')||!g2('phone')){er.hidden=false;er.textContent='Please add your name and phone number.';return false}er.hidden=true;return true}
 function g2(n){return (fm.elements[n].value||'').trim()}
 fm._build=msg;fm.addEventListener('submit',e=>{e.preventDefault();if(!ok())return;const ios=/iP(hone|ad|od)/.test(navigator.userAgent),b=encodeURIComponent(msg());location.href='sms:'+fm.dataset.sms+(ios?'&':'?')+'body='+b});
 const cp=$('#copy',fm);cp&&cp.addEventListener('click',async()=>{if(!ok())return;try{await navigator.clipboard.writeText(msg());cp.querySelector('.lbl').textContent='Copied: now call or paste'}catch(e){cp.querySelector('.lbl').textContent='Copy not available'}});
 fm.elements.need&&$$('input[name=need]',fm).forEach(x=>x.addEventListener('change',()=>{$('.emnote',fm).hidden=x.value!=='Emergency'||!x.checked}))}
/* demo pill */
const dm=$('.demo button');dm&&dm.addEventListener('click',()=>dm.parentElement.remove());
})();
