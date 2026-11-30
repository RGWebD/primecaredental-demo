import asyncio,sys,json,io,re
from collections import Counter
from playwright.async_api import async_playwright
import http.server,threading,functools,socketserver
from PIL import Image
import imagehash
BASEURL=sys.argv[1] if len(sys.argv)>1 else None
if not BASEURL:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
    socketserver.TCPServer.allow_reuse_address=True
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',8971),functools.partial(Q,directory='/workspace/primecaredental/site')); threading.Thread(target=srv.serve_forever,daemon=True).start()
    BASEURL='http://127.0.0.1:8971/'
LIVE=BASEURL.startswith('https')
PAGES=['index','services','doctors','patients','reviews','contact']+(['404'] if LIVE else [])
BANNED=[r'new office',r'brand-new',r'\bLatisha\b',r'\bAna\b',r'\bJackie\b',r'\bBea\b',r'mother',r'daughter',r'book online',r'online booking',r'accepting new patients',r'since 1998']
fails=[]
def F(m): fails.append(m); print('FAIL',m,flush=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        # intro door check
        ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page()
        await pg.goto(BASEURL+('' if LIVE else 'index.html'),wait_until='load'); await pg.wait_for_timeout(600)
        has=await pg.evaluate("!!document.querySelector('#door')")
        await pg.wait_for_timeout(3200)
        gone=await pg.evaluate("!document.querySelector('#door') && document.body.classList.contains('go') && getComputedStyle(document.documentElement).overflow!=='hidden'")
        if not (has and gone): F(f'intro door has={has} gone={gone}')
        await ctx.close()
        for w,h in [(1440,900),(390,844)]:
            for rm in ['no-preference','reduce']:
                ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion=rm)
                await ctx.add_init_script("try{sessionStorage.setItem('pcd-door','1')}catch(e){}")
                pg=await ctx.new_page(); errs=[]
                pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
                pg.on('pageerror',lambda e: errs.append(str(e)))
                for n in PAGES:
                    errs.clear()
                    url=BASEURL+(('' if n=='index' and LIVE else n+'.html') if n!='404' else 'no-such-page-xyz')
                    r=await pg.goto(url,wait_until='domcontentloaded' if n=='contact' else 'load',timeout=60000)
                    if n!='404' and r.status!=200: F(f'{n} status {r.status}')
                    y=0
                    while y < await pg.evaluate('document.body.scrollHeight'):
                        await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60); y+=420
                    await pg.wait_for_timeout(2600)
                    res=await pg.evaluate('''()=>{
                      const W=document.documentElement.clientWidth,sw=document.documentElement.scrollWidth;
                      const broken=[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src'));
                      const hidden=[...document.querySelectorAll('[data-r],.hero h1 .ln>span')].filter(e=>parseFloat(getComputedStyle(e).opacity)<0.99||(e.matches('.ln>span')&&getComputedStyle(e).transform!=='none')).length;
                      const odo=[...document.querySelectorAll('[data-odo]')].map(e=>{const v=e.dataset.odo;const cols=[...e.querySelectorAll('.col')];if(!cols.length)return [v,e.textContent];let s='';let ci=0;for(const ch of v){if(/\\d/.test(ch)){const c=cols[ci++].firstChild;const m=new DOMMatrix(getComputedStyle(c).transform);const fs=parseFloat(getComputedStyle(e).fontSize);s+=String(Math.round(-m.m42/fs))}else s+=ch}return [v,s]});
                      const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent);
                      const imgs=[...document.images].filter(i=>i.getAttribute('src')&&!/\\.svg/.test(i.src)&&!i.closest('.tlb')).map(i=>i.currentSrc||i.src);
                      const t=[document.title,(document.querySelector('meta[name=description]')||{}).content,(document.querySelector('link[rel=canonical]')||{}).href,(document.querySelector('meta[name=robots]')||{}).content];
                      const h1=document.querySelectorAll('h1').length;
                      const ring=[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);return s.position==='fixed'&&s.pointerEvents==='none'&&s.borderRadius.includes('50%')}).length;
                      const txt=document.body.innerText;
                      const ph=(txt.match(/\\{[A-Z_]+\\}/g)||[]);
                      const offBtns=[...document.querySelectorAll('main .btn')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&(r.right>W+1||r.left<-1)}).length;
                      const demo=document.querySelector('.demo');let dv=null;if(demo){const s=getComputedStyle(demo),r=demo.getBoundingClientRect();dv={disp:s.display,w:r.width,right:r.right}}
                      const nonrev=[...document.querySelectorAll('main *:not(blockquote):not(blockquote *)')].filter(e=>!e.closest('blockquote')).map(e=>[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join(' ')).join(' ');
                      const stuck=[...document.querySelectorAll('[pathLength]')].filter(p=>p.closest('.in')&&parseFloat(getComputedStyle(p).strokeDashoffset)>0.2).length;
                      return {W,sw,broken,hidden,odo,ld,imgs,t,h1,ring,ph,offBtns,dv,nonrev,stuck}}''')
                    tag=f'{n}@{w}/{rm}'
                    if res['sw']>res['W']: F(f'{tag} overflow {res["sw"]}>{res["W"]}')
                    if res['broken']: F(f'{tag} broken {res["broken"]}')
                    if res['hidden']: F(f'{tag} hidden after scroll {res["hidden"]}')
                    for want,got in res['odo']:
                        if want!=got: F(f'{tag} odometer {want}!={got}')
                    if res['h1']!=1: F(f'{tag} h1 count {res["h1"]}')
                    if res['t'][3]!='noindex': F(f'{tag} robots meta {res["t"][3]}')
                    if res['ring']: F(f'{tag} possible cursor ring')
                    if res['ph']: F(f'{tag} placeholder leak {res["ph"]}')
                    if res['offBtns']: F(f'{tag} {res["offBtns"]} buttons outside viewport')
                    if res['stuck'] and rm=='no-preference': F(f'{tag} {res["stuck"]} pathLength strokes not drawn')
                    for pat in BANNED:
                        if re.search(pat,res['nonrev'],re.I): F(f'{tag} banned phrase outside reviews: {pat}')
                    for s in res['ld']:
                        o=json.loads(s); o.pop('review',None)
                        if re.search(r'Latisha|Ana\b|Jackie|mother|new patients',json.dumps(o)): F(f'{tag} banned term in JSON-LD')
                    dv=res['dv']
                    if dv:
                        if w==390 and dv['disp']!='none': F(f'{tag} demo tab visible on phone')
                        if w==1440 and (dv['disp']=='none' or dv['w']>40): F(f'{tag} demo tab size {dv}')
                    e2=[x for x in errs if not re.search(r'google|maps|gstatic|404',x,re.I)]
                    if e2: F(f'{tag} console {e2[:3]}')
                    for s in res['ld']:
                        try: json.loads(s)
                        except Exception as ex: F(f'{tag} bad json-ld {ex}')
                    if w==390 and rm=='no-preference' and n=='index':
                        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300); await pg.click('.burger'); await pg.wait_for_timeout(500)
                        vis=await pg.evaluate("getComputedStyle(document.querySelector('#mnav')).visibility")
                        if vis!='visible': F('mobile menu did not open')
                        await pg.click('.burger'); await pg.wait_for_timeout(400)
                    if n in('index','services') and rm=='no-preference':
                        await pg.click('.tabs [role=tab]:nth-of-type(5)'); await pg.wait_for_timeout(300)
                        ok=await pg.evaluate("(()=>{const t=document.querySelector('.tabs [aria-selected=true]');return t&&t.dataset.t===document.querySelector('.spanel h3').textContent})()")
                        if not ok: F(f'{tag} shade guide panel mismatch')
                        await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(200)
                        k=await pg.evaluate("document.activeElement.id")
                        if k!='tab-dentures': F(f'{tag} arrow key went to {k}')
                    if n=='patients' and rm=='no-preference':
                        await pg.click('.gal button:nth-of-type(2)'); await pg.wait_for_timeout(500)
                        on=await pg.evaluate("document.querySelector('.tlb').classList.contains('on')&&document.querySelector('.tlb img').naturalWidth>0")
                        if not on: F(f'{tag} lightbox failed')
                        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
                    if n=='contact' and rm=='no-preference':
                        await pg.fill('form [name=name]','Test Person'); await pg.fill('form [name=phone]','555'); 
                        await pg.evaluate("document.querySelector('form[data-mailto]').addEventListener('submit',e=>{},{once:true})")
                        await pg.route('**/*',lambda route: route.continue_())
                        body=await pg.evaluate("(()=>{const f=document.querySelector('form[data-mailto]');const o=Object.getOwnPropertyDescriptor(Location.prototype,'href');let u='';try{f.requestSubmit()}catch(e){};return f._last||''})()")
                        if 'Test Person' not in body: F(f'{tag} request form body missing')
                    if w==1440 and rm=='no-preference':
                        for u,c in Counter(res['imgs']).items():
                            if c>1: F(f'{n} duplicate image {u} x{c}')
                        print(n,'imgs',len(set(res['imgs'])),'|',res['t'][0][:70],'| desc',len(res['t'][1] or ''),'|',res['t'][2],flush=True)
                await ctx.close()
        await b.close()
asyncio.run(main())
print('FAILS',len(fails))
