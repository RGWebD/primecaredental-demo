(()=>{const d=document,w=window,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=d)=>r.querySelector(s),$$=(s,r=d)=>[...r.querySelectorAll(s)];
/* intro door (home only, once per session) */
const door=$('#door');
const go=()=>d.body.classList.add('go');
if(door){let seen=false;try{seen=sessionStorage.getItem('pcd-door')}catch(e){}
 if(seen||RM){door.remove();go()}else{d.documentElement.style.overflow='hidden';
  const open=()=>{if(door.classList.contains('open'))return;door.classList.add('open');try{sessionStorage.setItem('pcd-door',1)}catch(e){}
   d.documentElement.style.overflow='';setTimeout(go,500);setTimeout(()=>door.remove(),1800)};
  setTimeout(open,1500);door.addEventListener('click',open);d.addEventListener('keydown',e=>{if(e.key==='Escape')open()},{once:true})}}
else go();
/* header, progress, mobile bar */
const hdr=$('.hdr'),prog=$('.prog'),mbar=$('.mbar');
const onS=()=>{const y=scrollY,h=d.documentElement.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('stuck',y>10);
 prog&&(prog.style.transform=`scaleX(${h>0?y/h:0})`);mbar&&mbar.classList.toggle('show',y>innerHeight*.5);
 $$('[data-par]').forEach(el=>{const r=el.getBoundingClientRect();const p=Math.max(-1,Math.min(1,(r.top+r.height/2-innerHeight/2)/innerHeight));el.style.setProperty('--p',p.toFixed(3))});
 $$('.steps,.tl').forEach(el=>{const r=el.getBoundingClientRect();const p=Math.max(0,Math.min(1,(innerHeight*.75-r.top)/r.height));el.style.setProperty(el.classList.contains('tl')?'--tp':'--sp',p.toFixed(3));
  $$(el.classList.contains('tl')?'.tli':'.step',el).forEach(s=>{if(s.getBoundingClientRect().top<innerHeight*.75)s.classList.add('lit')})});};
addEventListener('scroll',onS,{passive:true});addEventListener('resize',onS);onS();
/* burger */
const bg=$('.burger');bg&&bg.addEventListener('click',()=>{const o=d.body.classList.toggle('menu-open');bg.setAttribute('aria-expanded',o)});
$$('.mnav a').forEach(a=>a.addEventListener('click',()=>d.body.classList.remove('menu-open')));
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r],.wk-wrap,.smile-wrap,[data-odo]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* odometer */
$$('[data-odo]').forEach(el=>{const v=el.dataset.odo;el.innerHTML='<span class="sr">'+v+'</span>';
 [...v].forEach((ch,i)=>{if(!/\d/.test(ch)){const s=d.createElement('span');s.textContent=ch;s.setAttribute('aria-hidden','true');el.appendChild(s);return}
  const c=d.createElement('span');c.className='col';c.setAttribute('aria-hidden','true');const st=d.createElement('span');
  for(let k=0;k<=9;k++){const x=d.createElement('i');x.textContent=k;st.appendChild(x)}c.appendChild(st);el.appendChild(c);
  const set=()=>{st.style.transitionDelay=(i*.12)+'s';st.style.transform=`translateY(-${+ch}em)`};
  if(RM)set();else{const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){set();o.disconnect()}});o.observe(el)}})});
/* hours (America/New_York) */
const H=JSON.parse(($('#hours-data')||{}).textContent||'null');
if(H){const now=()=>{const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'long',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date());
  const g=t=>p.find(x=>x.type===t).value;return{day:g('weekday'),m:(+g('hour'))*60+(+g('minute'))}};
 const mins=s=>{const[a,b]=s.split(':');return a*60+ +b};
 const fmt=s=>{let[h,m]=s.split(':').map(Number);const ap=h>=12?'PM':'AM';h=h%12||12;return h+(m?':'+String(m).padStart(2,'0'):'')+' '+ap};
 const DAYS=H.map(x=>x[0]);
 const status=()=>{const n=now(),i=DAYS.indexOf(n.day),t=H[i];
  if(t[1]&&n.m>=mins(t[1])&&n.m<mins(t[2]))return{open:true,txt:`Open now · closes ${fmt(t[2])}${n.day==='Thursday'?' (half day)':''}`};
  if(t[1]&&n.m<mins(t[1]))return{open:false,txt:`Closed now · opens today at ${fmt(t[1])}`};
  for(let k=1;k<=7;k++){const j=(i+k)%7,u=H[j];if(u[1])return{open:false,txt:`Closed now · opens ${k===1?'tomorrow':DAYS[j]} at ${fmt(u[1])}`}}
  return{open:false,txt:'Call for hours'}};
 const paint=()=>{const s=status(),n=now();
  $$('[data-status]').forEach(el=>{el.classList.toggle('st-open',s.open);el.classList.toggle('st-closed',!s.open);const t=$('.txt',el);t&&(t.textContent=s.txt)});
  $$('.wk .d').forEach(el=>el.classList.toggle('today',el.dataset.day===n.day));
  $$('.hlist li').forEach(el=>el.classList.toggle('today',el.dataset.day===n.day));
  $$('.wk').forEach(wk=>{const lo=+wk.dataset.lo,hi=+wk.dataset.hi;let ln=$('.now',wk);const col=$(`.d[data-day="${n.day}"] .col`,wk);
   if(col&&n.m>=lo&&n.m<=hi){if(!ln){ln=d.createElement('i');ln.className='now';ln.setAttribute('aria-hidden','true')}col.appendChild(ln);ln.style.top=((n.m-lo)/(hi-lo)*100)+'%'}else if(ln)ln.remove()})};
 paint();setInterval(paint,30000)}
/* shade guide */
$$('.guide-wrap').forEach(gw=>{const tabs=$$('[role=tab]',gw),pan=$('.spanel',gw);let i=0,auto=!RM,tm;
 const sel=(k,focus)=>{i=(k+tabs.length)%tabs.length;tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1});
  const t=tabs[i];pan.style.setProperty('--c',t.style.getPropertyValue('--c'));$('.sn',pan).textContent=t.dataset.n;$('h3',pan).textContent=t.dataset.t;$('p',pan).textContent=t.dataset.d;
  const a=$('a.more',pan);a&&(a.href=t.dataset.href);pan.setAttribute('aria-labelledby',t.id);pan.classList.remove('flip');void pan.offsetWidth;pan.classList.add('flip');focus&&t.focus()};
 const stop=()=>{auto=false;clearInterval(tm)};
 tabs.forEach((t,j)=>{t.addEventListener('click',()=>{stop();sel(j)});t.addEventListener('keydown',e=>{const k={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];
  if(k){e.preventDefault();stop();sel(i+k,true)}if(e.key==='Home'){e.preventDefault();stop();sel(0,true)}if(e.key==='End'){e.preventDefault();stop();sel(tabs.length-1,true)}})});
 gw.addEventListener('pointerenter',()=>clearInterval(tm));
 const vis=new IntersectionObserver(es=>{clearInterval(tm);if(es[0].isIntersecting&&auto)tm=setInterval(()=>sel(i+1),3200)});vis.observe(gw);sel(0)});
/* carousel */
$$('.car').forEach(c=>{const tr=$('.trk',c),sl=$$('.sl',c),dots=$$('.cdots button',c.parentElement);let i=0,tm;
 const to=k=>{i=(k+sl.length)%sl.length;tr.style.transform=`translateX(-${i*100}%)`;dots.forEach((b,j)=>b.setAttribute('aria-current',j===i));sl.forEach((s,j)=>{s.setAttribute('aria-hidden',j!==i);$$('a,button',s).forEach(x=>x.tabIndex=j===i?0:-1)})};
 dots.forEach((b,j)=>b.addEventListener('click',()=>{to(j);stop()}));
 const play=()=>{if(!RM){clearInterval(tm);tm=setInterval(()=>to(i+1),6500)}},stop=()=>clearInterval(tm);
 c.addEventListener('mouseenter',stop);c.addEventListener('mouseleave',play);c.addEventListener('focusin',stop);c.addEventListener('focusout',play);
 let sx=null;c.addEventListener('pointerdown',e=>sx=e.clientX);c.addEventListener('pointerup',e=>{if(sx!==null){const dx=e.clientX-sx;if(Math.abs(dx)>40){to(i+(dx<0?1:-1));stop()}}sx=null});
 to(0);play()});
/* lightbox */
const lb=$('.tlb');if(lb){const im=$('img',lb),cap=$('figcaption',lb);let list=[],i=0,last;
 const show=k=>{i=(k+list.length)%list.length;const b=list[i];im.src=b.dataset.full;im.alt=$('img',b).alt;cap.textContent=b.dataset.cap||''};
 const open=(b)=>{last=b;list=$$('button[data-full]',b.closest('.gal'));show(list.indexOf(b));lb.classList.add('on');lb.setAttribute('aria-hidden','false');$('.x',lb).focus();d.body.style.overflow='hidden'};
 const close=()=>{lb.classList.remove('on');lb.setAttribute('aria-hidden','true');d.body.style.overflow='';im.removeAttribute('src');last&&last.focus()};
 $$('button[data-full]').forEach(b=>b.addEventListener('click',()=>open(b)));
 $('.x',lb).onclick=close;$('.pv',lb).onclick=()=>show(i-1);$('.nx',lb).onclick=()=>show(i+1);
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 d.addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1);
  if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(d.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}});
 let sx=null;lb.addEventListener('pointerdown',e=>sx=e.clientX);lb.addEventListener('pointerup',e=>{if(sx!==null&&Math.abs(e.clientX-sx)>50)show(i+(e.clientX<sx?1:-1));sx=null})}
/* tilt + magnetic (pointer devices only) */
if(!RM&&matchMedia('(hover:hover)').matches){
 $$('[data-tilt]').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateX(${-y*6}deg) rotateY(${x*8}deg) translateY(-4px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
 $$('[data-mag]').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')})}
/* demo tab */
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('pcd-demo'))dm.remove()}catch(e){}const x=$('button',dm);x&&x.addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('pcd-demo',1)}catch(e){}})}
/* request-a-time form → pre-filled email (nothing is submitted to a server) */
$$('form[data-mailto]').forEach(f=>{f.addEventListener('submit',e=>{e.preventDefault();const fd=new FormData(f);
 const days=fd.getAll('day').join(', ')||'Any day',time=fd.getAll('time').join(', ')||'Any time';
 const body=`Hello Prime Care Dental,\n\nI'd like to request an appointment time.\n\nName: ${fd.get('name')||''}\nPhone: ${fd.get('phone')||''}\nCurrent patient: ${fd.get('current')||'—'}\nPreferred day(s): ${days}\nPreferred time: ${time}\nReason for visit: ${fd.get('reason')||''}\n\nPlease call or email me to confirm. Thank you!`;
 f._last=body;location.href=`mailto:${f.dataset.mailto}?subject=${encodeURIComponent('Appointment request: '+(fd.get('name')||'new request'))}&body=${encodeURIComponent(body)}`})});
})();
