#!/usr/bin/env python3
"""Static site generator: Prime Care Dental demo (RGWebD). Facts + sources: data.py / ../notes.md."""
import json, shutil, sys
from pathlib import Path
from html import escape as e
from PIL import Image, ImageDraw, ImageFont
from data import *
GEN=Path(__file__).parent
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else GEN.parent/'site'
BASE='https://rgwebd.github.io/primecaredental-demo/'
REPO='/primecaredental-demo/'
REVS=json.load(open(GEN/'src'/'greviews.json'))
EXTRA_REV=dict(name=None,age='Feb 2026',src='Google review (via BestProsInTown mirror)',text="An independent dentist office is way better than these corporate dentist offices. I’ve been coming to Dr. Alon Alon since I was 4 years old and I’m 32 now. Along with her staff, Latisha and Ana, have watched me grow into a man. My whole family comes here (both sides). I moved away and tried Aspen Dental and hated it. Now that I’m back in Jacksonville, I’ll always stick with Prime Care.")
SHADES=['#FFFFFF','#F3FAFD','#E7F5FA','#DBF1F6','#CFECF1','#C2E8EB','#B5E3E4','#A7DDDB']   # cool enamel→aqua ramp (no warm shades)
# ---------- assets ----------
if OUT.exists():
    for p in OUT.iterdir():
        if p.name=='.git': continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()
OUT.mkdir(exist_ok=True)
A=OUT/'assets'; (A/'img').mkdir(parents=True); (A/'fonts').mkdir()
for f in (GEN/'img').glob('*.webp'): shutil.copy(f,A/'img'/f.name)
for f in (GEN/'fonts').glob('*.woff2'): shutil.copy(f,A/'fonts'/f.name)
(A/'styles.css').write_text((GEN/'src'/'faces.css').read_text()+'\n'+(GEN/'src'/'styles.css').read_text())
shutil.copy(GEN/'src'/'script.js',A/'script.js')
for f in ['logo-h-dark-on-light.svg','logo-h-light-on-dark.svg','emblem.svg','emblem-light.svg','favicon.svg','logo-stacked.svg']: shutil.copy(GEN/'brand'/f,A/f)
shutil.copy(GEN/'brand'/'favicon.ico',OUT/'favicon.ico'); shutil.copy(GEN/'brand'/'fav-180.png',OUT/'apple-touch-icon.png'); shutil.copy(GEN/'brand'/'fav-512.png',A/'icon-512.png')
ETCH=(GEN/'brand'/'door-etch.svg').read_text()
# OG image: door photo + logo panel
og=Image.new('RGB',(1200,630),(14,42,59)); ph=Image.open(GEN/'img'/'suite-306-door.webp').convert('RGB')
W,H=ph.size; ph=ph.crop((int(W*.1),0,int(W*.1)+int(H*560/630),H)).resize((560,630),Image.LANCZOS); og.paste(ph,(640,0))
dr=ImageDraw.Draw(og)
SF='/usr/share/fonts/truetype/sand-box/google/'
def tf(path,sz,var=None):
    f=ImageFont.truetype(path,sz)
    if var:
        try: f.set_variation_by_axes(var)
        except Exception: pass
    return f
fb=tf(SF+'Bricolage Grotesque/BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf',92,[96,78,800])
fi=tf(SF+'Instrument Serif/InstrumentSerif-Italic.ttf',50); fs=tf(SF+'Inter Tight/InterTight-VariableFont_wght.ttf',27)
mk=Image.open(GEN/'brand'/'fav-512.png').convert('RGBA').resize((110,110)); og.paste(mk,(60,60),mk)
dr.text((60,205),'Prime Care',font=fb,fill=(255,255,255)); dr.text((62,300),'Dental',font=fi,fill=(126,227,212))
dr.text((62,400),'Suite 306 · Kingsley Ave · Orange Park, FL',font=fs,fill=(214,230,239)); dr.text((62,446),f'★ {RATING} · {NREV} Google reviews',font=fs,fill=(126,227,212))
og.save(A/'og-image.jpg',quality=86)
DIM={}
def dims(n):
    if n not in DIM: DIM[n]=Image.open(GEN/'img'/f'{n}.webp').size
    return DIM[n]
def pic(n,alt,cls='',eager=False,attrs=''):
    w,h=dims(n); c=f' class="{cls}"' if cls else ''
    load='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="assets/img/{n}.webp" width="{w}" height="{h}" alt="{e(alt)}"{c} {load} decoding="async" {attrs}>'
P={'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
'cal':'<rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18"/>',
'pin':'<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
'mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m22 7-10 6L2 7"/>',
'shield':'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
'heart':'<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
'book':'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
'search':'<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
'arrow':'<path d="M5 12h14M13 5l7 7-7 7"/>','spark':'<path d="M12 2c.6 4.6 2.4 7 7 8-4.6 1-6.4 3.4-7 8-.6-4.6-2.4-7-7-8 4.6-1 6.4-3.4 7-8z"/>',
'clock':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>','card':'<rect x="2" y="5" width="20" height="14" rx="3"/><path d="M2 10h20M6 15h4"/>',
'access':'<circle cx="12" cy="4" r="2"/><path d="M19 13v-2c-1.5 0-3-.5-4-1.5l-1.3-1.4c-.4-.4-1-.6-1.5-.6H11c-1.1 0-2 .9-2 2v5.5"/><path d="M9 13a5 5 0 1 0 6 5.5"/>'}
def ic(n,cls=''): return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
SPK=f'<svg class="spark" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{P["spark"].replace("<path","<path fill=\"currentColor\"")}</svg>'
NAV=[('index.html','Home'),('services.html','Services'),('doctors.html','Our Doctors'),('patients.html','Patients'),('reviews.html','Reviews'),('contact.html','Contact')]
def stars(v,label=True):
    return f'<span class="stars" style="--v:{v}" role="img" aria-label="{v} out of 5 stars"><i></i></span>'
def status_chip(): return f'<span class="status" data-status><span class="dot"></span><span class="txt">Mon–Wed 8:30–5 · Thu 8:30–12</span></span>'
def call_btn(cls='call',txt=None,attrs='data-mag'): return f'<a class="btn {cls}" href="{TEL}" {attrs}>{ic("phone")}{txt or "Call "+PHONE}</a>'
def req_btn(cls='ghost',txt='Request a time'): return f'<a class="btn {cls}" href="contact.html#request">{ic("cal")}{txt}</a>'
def hdr(cur):
    links=''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in NAV)
    mlinks=''.join(f'<a class="l" href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"></div>
<header class="hdr"><div class="wrap bar"><a class="logo" href="index.html" aria-label="{NAME} home"><img src="assets/logo-h-dark-on-light.svg" width="342" height="100" alt="{NAME}"></a>
<nav class="nav" aria-label="Main">{links}</nav><div class="ctas">{call_btn(txt="Call")}{req_btn('teal')}</div>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">{mlinks}<div class="ctas">{call_btn(txt="Call "+PHONE,attrs="")}{req_btn('teal')}</div></nav>'''
def hours_rows():
    out=[]
    for d,o,c in HOURS:
        def f(s):
            h,m=map(int,s.split(':')); ap='PM' if h>=12 else 'AM'; h=h%12 or 12; return f'{h}:{m:02d} {ap}'
        out.append(f'<li data-day="{d}"><span>{d}</span><span>{f(o)+" – "+f(c) if o else "Closed"}</span></li>')
    return ''.join(out)
def week_chart(dark=False):
    lo,hi=8*60,17*60+30
    cols=[]
    for d,o,c in HOURS:
        if o:
            a=int(o[:2])*60+int(o[3:]); b=int(c[:2])*60+int(c[3:])
            top=(a-lo)/(hi-lo)*100; ht=(b-a)/(hi-lo)*100
            lab='Half day' if d=='Thursday' else f'{(b-a)/60:g} hrs'
            bar=f'<span class="b" style="top:{top:.2f}%;height:{ht:.2f}%"><small>{lab}</small></span>'
        else: bar=''
        cols.append(f'<div class="d" data-day="{d}"><div class="col">{bar}</div><span class="lbl">{d[:3]}</span></div>')
    return f'''<div class="week wk-wrap"><div class="top"><b>The week at Suite 306</b>{status_chip()}</div>
<div class="wk" data-lo="{lo}" data-hi="{hi}" role="img" aria-label="Office hours: Monday to Wednesday 8:30 AM to 5 PM, Thursday 8:30 AM to 12 PM, closed Friday to Sunday"><div class="ax" aria-hidden="true"><span>8 AM</span><span>11</span><span>2 PM</span><span>5:30</span></div>{''.join(cols)}</div>
<ul class="hlist">{hours_rows()}</ul><p class="note">Hours as listed on Google. Their older website lists Thursday until 5 PM, so call ahead on Thursday afternoons. Live status uses Orange Park (Eastern) time.</p></div>'''
def ftr():
    return f'''<footer class="ftr"><div class="wrap"><div class="g">
<div><a class="logo" href="index.html"><img src="assets/logo-h-light-on-dark.svg" width="342" height="100" alt="{NAME}" loading="lazy"></a><p style="max-width:34ch;margin:0">General &amp; cosmetic dentistry in Orange Park, inside {PLAZA}.</p></div>
<div><h4>Pages</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div>
<div><h4>Visit</h4><ul><li>{ST}</li><li>{CITY}, {REGION} {ZIP}</li><li><a href="{TEL}">{PHONE}</a></li><li>Fax {FAX}</li><li><a href="{DIR}" rel="noopener" target="_blank">Get directions</a></li><li><a class="gbp" href="{GBP}" target="_blank" rel="noopener">Find us on Google ↗</a></li></ul></div>
<div><h4>Hours</h4><ul class="fh"><li>Mon–Wed · 8:30 AM – 5 PM</li><li>Thu · 8:30 AM – 12 PM</li><li>Fri–Sun · Closed</li><li><a class="gbp" href="{GBP}" target="_blank" rel="noopener">See our Google reviews ↗</a></li></ul></div></div>
<div class="bot"><span>© 2026 {LEGAL} · {ADDR}</span><span>Design preview by <a href="https://github.com/RGWebD" rel="noopener">RGWebD</a></span></div></div></footer>
<div class="mbar">{call_btn(txt="Call",attrs="")}{req_btn('call',"Request a time")}</div>
<aside class="demo" aria-label="Design preview notice"><a href="https://github.com/RGWebD" rel="noopener">Design preview by RGWebD</a><button type="button" aria-label="Hide preview notice">×</button></aside>'''
def ld_business():
    days=[{"@type":"OpeningHoursSpecification","dayOfWeek":d,"opens":o,"closes":c} for d,o,c in HOURS if o]
    rv=[{"@type":"Review","author":{"@type":"Person","name":r['name']},"reviewRating":{"@type":"Rating","ratingValue":int(r['stars'][0]),"bestRating":5},"reviewBody":r['text'],"publisher":{"@type":"Organization","name":"Google"}} for r in REVS]
    return {"@context":"https://schema.org","@type":"Dentist","@id":BASE+"#practice","name":NAME,"legalName":LEGAL,"alternateName":GNAME,"url":BASE,"telephone":"+1-904-215-2199","faxNumber":"+1-904-215-2188","email":EMAIL,
      "image":BASE+"assets/og-image.jpg","logo":BASE+"assets/icon-512.png",
      "address":{"@type":"PostalAddress","streetAddress":ST,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
      "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GBP,"openingHoursSpecification":days,
      "sameAs":[GBP,GBP_SHORT,GMAPS,NEXTDOOR,OLDSITE],"foundingDate":"1998-04-27","paymentAccepted":"Cash, Personal checks, Money orders, Credit cards, CareCredit",
      "amenityFeature":[{"@type":"LocationFeatureSpecification","name":a,"value":True} for a in ACCESS],
      "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":NREV,"bestRating":5},"review":rv,
      "employee":[{"@type":"Person","name":d['name'],"honorificSuffix":d['cred'].replace('.',''),"jobTitle":"General dentist"} for d in DOCTORS],
      "knowsAbout":[s[1] for s in SERVICES],
      "hasOfferCatalog":{"@type":"OfferCatalog","name":"Dental services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1]}} for s in SERVICES]}}
def crumbs_ld(name,href):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":name,"item":BASE+href}]}
def page(fn,title,desc,body,lds=(),intro=''):
    can=BASE+('' if fn=='index.html' else fn)
    ld=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex"><link rel="canonical" href="{can}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{can}"><meta property="og:image" content="{BASE}assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}assets/og-image.jpg">
<meta name="theme-color" content="#0A7187"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon.ico" sizes="any"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/bricolage-var.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="assets/styles.css">{ld}
<script type="application/json" id="hours-data">{json.dumps([[d,o,c] for d,o,c in HOURS])}</script></head>
<body>{intro}{hdr(fn)}<main id="main">{body}</main>{ftr()}
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true"><button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous photo">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="nx" aria-label="Next photo">›</button></div>
<script src="assets/script.js" defer></script></body></html>'''
    (OUT/fn).write_text(html)
def phero(kick,h1,lead,crumb,media,ctas=True):
    return f'''<section class="phero"><div class="wrap grid"><div><p class="crumbs"><a href="index.html">Home</a> / {crumb}</p><p class="kick">{kick}</p><h1>{h1}</h1><p class="lead">{lead}</p>
{f'<div class="ctas">{call_btn()}{req_btn()}</div>' if ctas else ''}</div>{media}</div></section>'''
def cta(title,lead,word='SMILE'):
    return f'''<section class="cta dark" data-par><span class="bigw" aria-hidden="true">{word}</span><div class="wrap"><p class="kick" style="justify-content:center">Suite 306 · Kingsley Ave</p><h2>{title}</h2><p class="lead">{lead}</p>
<div class="ctas">{call_btn(cls="call xl")}{req_btn('ghost')}</div></div></section>'''
def rq(r,cls=''):
    if r.get('stars'):
        n=int(r['stars'][0]); head=f'{stars(n)}'
    else: head='<span class="chip">Google review</span>'
    nm=r['name'] or 'Google reviewer'
    txt=e(r['text']).replace('\n\n','</p><p>').replace('\n',' ')
    src=r.get('src','Google review')
    return f'<blockquote class="rq {cls}"{"" if "nor" in cls else " data-r"}>{head}<p>{txt}</p><footer><b>{e(nm)}</b><span>{e(src)} · {e(r["age"])}</span></footer></blockquote>'
def guide(dark=True,link_base='services.html'):
    tabs=''.join(f'<button class="tab" role="tab" id="tab-{s[0]}" aria-controls="spanel" aria-selected="false" tabindex="-1" style="--c:{SHADES[i]}" data-n="Shade {i+1:02d}" data-t="{e(s[1])}" data-d="{e(s[3])}" data-href="{link_base}#{s[0]}"><span class="t"></span><span class="stem"></span><span class="nm">{e(s[1])}</span><span class="n">{i+1:02d}</span></button>' for i,s in enumerate(SERVICES))
    return f'''<div class="shade guide-wrap"><div class="guide" data-r="l"><div class="tabs" role="tablist" aria-label="Services">{tabs}</div><div class="holder" aria-hidden="true"></div></div>
<div class="spanel" id="spanel" role="tabpanel" aria-live="polite" data-r="r"><span class="sw" aria-hidden="true"></span><span class="sn">Shade 01</span><h3>{e(SERVICES[0][1])}</h3><p>{e(SERVICES[0][3])}</p>
<div class="ctas"><a class="btn call" href="{TEL}">{ic("phone")}Ask about this</a><a class="btn ghost more" href="{link_base}#{SERVICES[0][0]}">Details</a></div></div></div>'''
RAT_TXT=f'{RATING} stars from {NREV} Google reviews'
# ================= HOME =================
INTRO=f'''<div class="door" id="door" aria-hidden="true"><div class="leaf">{ETCH}<span class="handle"></span></div><button class="skipb" type="button" tabindex="-1">Skip intro</button></div>'''
home=f'''<section class="hero" data-par><span class="giant" aria-hidden="true">Smile</span><div class="wrap grid">
<div><p class="kick">General &amp; cosmetic dentistry · Orange Park, FL</p>
<h1><span class="ln"><span>Dental care</span></span><span class="ln"><span>you stay with</span></span><span class="ln"><span class="it">for years.</span></span></h1>
<p class="lead">{NAME} is the independent practice of Dr. Mary Rose Alon-Alon and Dr. Claire Alon-Alon Sayoc, in Suite 306 on Kingsley Avenue. Cleanings and fillings, crowns, veneers and implants, all under one roof.</p>
<div class="ctas">{call_btn(cls="call xl")}{req_btn()}</div>
<div class="trust"><a class="tchip" href="reviews.html">{stars(RATING)} <span>{RATING} · {NREV} Google reviews</span></a><span class="tchip">{status_chip()}</span></div></div>
<figure class="arch" style="margin:0"><span class="ring" aria-hidden="true"></span><div class="frame">{pic("suite-306-door","The glass front door of Suite 306, lettered Prime Care Dental with both doctors' names",eager=True)}{SPK}</div>
<figcaption class="tag"><b>Suite 306</b><span>{ST} · inside {PLAZA}</span></figcaption></figure></div></section>
<div class="mq" aria-hidden="true"><div class="tr">{''.join(f'<span>{e(s[1])}</span>' for s in SERVICES)*2}</div></div>
<section class="sec dark"><div class="wrap"><p class="kick">What they do</p><h2 style="max-width:18ch">Pick a shade. <span class="it">See the service.</span></h2>
<p class="lead" style="margin-bottom:44px">Every service listed on their own website, laid out like the shade guide on a dentist's tray. Tap a tab or use the arrow keys.</p>{guide()}</div></section>
<section class="sec"><div class="wrap"><p class="kick">How they practice</p><h2 style="max-width:20ch">Health care, <span class="it">not disease care.</span></h2>
<div class="cards" style="margin-top:40px">{''.join(f'<article class="card" data-tilt data-r style="transition-delay:{i*.08}s"><div class="ic">{ic(["search","shield","book","heart"][i])}</div><h3>{t}</h3><p>{d}</p><span class="chip">From their site</span></article>' for i,(t,d) in enumerate(PRINCIPLES))}</div></div></section>
<section class="sec dark"><div class="wrap"><p class="kick">By the numbers</p><h2 style="max-width:18ch">A practice with <span class="it">long roots</span> on Kingsley Ave.</h2>
<div class="stats"><div class="stat"><div class="v" data-odo="1998">1998</div><p class="l">Prime Care Dental Center, P.A. incorporated in Florida (April 27, 1998)</p><span class="chip">Florida Div. of Corporations</span></div>
<div class="stat smile-wrap"><div class="v" data-odo="4.4">4.4</div><svg class="smile-g" viewBox="0 0 200 70" aria-hidden="true"><path class="trk" d="M10 10Q100 120 190 10" fill="none" stroke-width="10" stroke-linecap="round"/><path class="val" pathLength="1" style="--f:{RATING/5}" d="M10 10Q100 120 190 10" fill="none" stroke-width="10" stroke-linecap="round"/></svg><p class="l">Average Google rating</p></div>
<div class="stat"><div class="v" data-odo="{NREV}">{NREV}</div><p class="l">Google reviews</p></div>
<div class="stat"><div class="v" data-odo="2">2</div><p class="l">Florida-licensed dentists: a D.D.S. and a D.M.D.</p><span class="chip">NPPES registry</span></div></div></div></section>
<section class="sec paper"><div class="wrap split"><div data-r="l"><p class="kick">Hours</p><h2>Four days a week. <span class="it">Thursday mornings.</span></h2><p class="lead">Monday to Wednesday until 5, a half day on Thursday, and closed Friday through Sunday. Call before you come in.</p><div class="ctas" style="margin-top:24px">{call_btn()}<a class="btn ghost" href="{DIR}" target="_blank" rel="noopener">{ic("pin")}Directions</a></div></div>
<div data-r="r">{week_chart()}</div></div></section>
<section class="sec dark"><div class="wrap"><p class="kick">In their words</p><h2>Patients who <span class="it">stayed.</span></h2>
<div class="car" style="margin-top:34px"><div class="trk">{''.join(f'<div class="sl">{rq(r,"nor")}</div>' for r in [REVS[1],EXTRA_REV,REVS[4]])}</div></div>
<div class="cdots">{''.join(f'<button type="button" aria-label="Show review {i+1}"></button>' for i in range(3))}</div>
<p class="ctas" style="justify-content:center;margin-top:30px"><a class="btn ghost" href="reviews.html">Read more reviews</a><a class="btn call gbp" href="{GBP}" target="_blank" rel="noopener">See all {NREV} on Google ↗</a></p></div></section>
<section class="sec"><div class="wrap"><p class="kick">Explore</p><h2>Find your way around.</h2><div class="teas" style="margin-top:36px">
<a class="tea" href="services.html" data-r>{pic("treatment-room","A treatment room at Prime Care Dental, with an x-ray on the monitor")}<span class="arr">{ic("arrow")}</span><h3>Services</h3><p>All eight, from cleanings to implants.</p></a>
<a class="tea g" href="doctors.html" data-r style="transition-delay:.08s"><span class="big" aria-hidden="true">Dr.</span><span class="arr">{ic("arrow")}</span><h3>Our Doctors</h3><p>Dr. Mary Rose and Dr. Claire, with their licenses on record.</p></a>
<a class="tea" href="patients.html" data-r style="transition-delay:.16s">{pic("reception-lobby","The reception lobby with a TV, a console table and seating by the window")}<span class="arr">{ic("arrow")}</span><h3>Patients</h3><p>Payment, CareCredit, and the office.</p></a>
<a class="tea" href="contact.html" data-r style="transition-delay:.24s">{pic("waiting-room","Cushioned waiting room chairs under draped curtains")}<span class="arr">{ic("arrow")}</span><h3>Contact</h3><p>Map, phone, and a request-a-time form.</p></a></div></div></section>
{cta('Ready when <span class="it">you are.</span>','Call the front desk to book. Prefer to write? Send a request and the office can call you back.')}'''
FAQ=[('Where is Prime Care Dental?',f'{ADDR}, inside {PLAZA} on Kingsley Avenue in Orange Park.'),
('What are the office hours?','Google lists Monday to Wednesday 8:30 AM–5 PM and Thursday 8:30 AM–12 PM, closed Friday to Sunday. Their older website lists Thursday until 5 PM, so call ahead.'),
('Who are the dentists?','Dr. Mary Rose Alon-Alon, D.D.S. and Dr. Claire Alon-Alon Sayoc, D.M.D. Both are listed in the federal NPPES registry as general practice dentists with Florida dental licenses.'),
('How do I book an appointment?',f'Call {PHONE}. You can also use the request form on the Contact page, which opens a pre-filled email. The office confirms the actual time.'),
('What forms of payment do they accept?','Their site lists cash, personal checks, money orders and most major credit cards, with payment expected at the time of service. CareCredit financing is also offered.'),
('Do they take my dental insurance?','Their website asks patients to contact the office for insurance details, so call before your visit.'),
('What if I have a dental emergency?','Call the office. Their site says: "Should a dental emergency occur, we make every effort to see and care for you as soon as possible."'),
('Is the office wheelchair accessible?','Google lists a wheelchair-accessible entrance, parking lot and restroom.')]
def faq_html(items): return '<div class="faq">'+''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in items)+'</div>'
def faq_ld(items): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
page('index.html',f'{NAME} | General & Cosmetic Dentist in Orange Park, FL',f'{NAME}: Dr. Mary Rose Alon-Alon & Dr. Claire Alon-Alon Sayoc. Cleanings, fillings, crowns, veneers, implants and dentures at {ADDR}. Call {PHONE}.',home,[ld_business(),{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}],intro=INTRO)
# ================= SERVICES =================
svc=phero('Services','Eight services. <span class="it">One familiar door.</span>','These are the services Prime Care Dental lists on its own website. Not sure what you need? Call and the front desk will point you in the right direction.','Services',f'<div class="pf">{pic("treatment-room","A treatment room with a dental chair, instrument tray and x-ray monitor",eager=True)}</div>')
svc+=f'''<section class="sec dark"><div class="wrap">{guide(link_base="services.html")}</div></section>
<section class="sec"><div class="wrap"><p class="kick">Service by service</p><h2>The details.</h2><div class="svc" style="margin-top:36px">
{''.join(f'<article class="sv" id="{s[0]}" data-r><span class="tt" style="--c:{SHADES[i]}" aria-hidden="true">{i+1:02d}</span><div><h3>{e(s[1])}</h3><p>{e(s[3])}</p><span class="chip">Listed on their website</span></div></article>' for i,s in enumerate(SERVICES))}</div>
<p class="note" style="margin-top:22px">Their homepage also mentions "Additional Services." Call to ask about anything not listed here.</p></div></section>
<section class="sec dark"><div class="wrap"><p class="kick">A first visit</p><h2 style="max-width:18ch">How it <span class="it">usually goes.</span></h2><div class="steps" style="margin-top:44px">
<div class="step"><h3>Call or request</h3><p>Call {PHONE}, or send a request and the office confirms a time.</p></div>
<div class="step"><h3>Medical history</h3><p>Their site says a review of your medical history helps them keep track of medications and conditions that affect dental health.</p></div>
<div class="step"><h3>Thorough exam</h3><p>A check of your teeth and gums, an oral cancer exam, and x-rays when necessary.</p></div>
<div class="step"><h3>Your plan</h3><p>Comprehensive treatment planning, with payment and CareCredit options explained.</p></div></div></div></section>
{cta('Questions about <span class="it">a treatment?</span>','The quickest answer is a phone call to the front desk.','CARE')}'''
page('services.html',f'Dental Services in Orange Park, FL | {NAME}','Cleanings & exams, tooth-colored fillings, porcelain crowns, veneers, dental implants, dentures & partials, whitening and dental emergencies at Prime Care Dental, Orange Park.',svc,[ld_business(),crumbs_ld('Services','services.html')])
# ================= DOCTORS =================
def doc_card(d,i):
    facts=''.join(f'<li><span>{e(t)}</span><span class="chip">{e(s)}</span></li>' for t,s in d['facts'])
    return f'''<article class="doc" id="{d['id']}" data-r style="transition-delay:{i*.1}s"><div class="mono" aria-hidden="true">{d['mono']}</div><h2>{e(d['name'])}</h2><p class="cr">{d['cred']}</p><ul class="facts">{facts}</ul></article>'''
docs=phero('Our Doctors','Two doctors, <span class="it">names on the door.</span>','Both dentists are named on the Suite 306 door and on the practice’s Google listing. Here is what the public records say about each.','Our Doctors',f'<div class="pf glass" role="img" aria-label="Illustration of the Suite 306 door lettering with both doctors’ names">{ETCH}<span class="handle" aria-hidden="true"></span></div>')
docs+=f'''<section class="sec"><div class="wrap"><div class="docs">{''.join(doc_card(d,i) for i,d in enumerate(DOCTORS))}</div>
<p class="note" style="margin-top:20px">Portraits aren't included because the practice hasn't published any. License numbers come from the federal NPPES registry. Confirm license status with the <a href="https://mqa-internet.doh.state.fl.us/MQASearchServices/HealthCareProviders" rel="noopener" target="_blank">Florida Department of Health license search</a>.</p></div></section>
<section class="sec dark"><div class="wrap split"><div><p class="kick">In their words</p><h2>“Skill and compassion <span class="it">go hand in hand.”</span></h2></div>
<div><p class="lead">“As a doctor, I recognize that my patients are unique individuals who have placed a great deal of trust in me and my team. That is just one reason why I value each and every patient relationship.”</p><span class="chip">From their website’s Meet the Doctor page</span></div></div></section>
<section class="sec dark" style="padding-top:0"><div class="wrap"><p class="kick">On the record</p><h2 style="margin-bottom:44px">A timeline from <span class="it">public sources.</span></h2><div class="tl">
<div class="tli"><span class="y">1998</span><h3>Prime Care Dental Center, P.A. is incorporated</h3><p>Filed April 27, 1998, and still active, with Dr. Alon-Alon as President and Dr. Sayoc as Vice President.</p><span class="chip">Florida Division of Corporations</span></div>
<div class="tli"><span class="y">Age 4 → 32</span><h3>“Since I was 4 years old”</h3><p>One patient wrote in 2026 that he has been coming to Dr. Alon Alon since he was 4 and is now 32.</p><span class="chip">Google review</span></div>
<div class="tli"><span class="y">2023</span><h3>Nextdoor Neighborhood Favorite</h3><p>Nextdoor lists Prime Care Dental as a Neighborhood Favorite in 2023…</p><a class="chip" href="{NEXTDOOR}" rel="noopener" target="_blank">Nextdoor ↗</a></div>
<div class="tli"><span class="y">2024</span><h3>…and again in 2024</h3><p>A second year as a Nextdoor Neighborhood Favorite.</p><a class="chip" href="{NEXTDOOR}" rel="noopener" target="_blank">Nextdoor ↗</a></div>
<div class="tli"><span class="y">Today</span><h3>{RATING} stars from {NREV} Google reviews</h3><p>Still at {ST}, inside {PLAZA}.</p><span class="chip">Google</span></div></div></div></section>
{cta('Meet them <span class="it">in person.</span>','Call to set up your first visit with Dr. Mary Rose or Dr. Claire.','306')}'''
pl=[{"@context":"https://schema.org","@type":"Person","name":d['name'],"honorificSuffix":d['cred'].replace('.',''),"jobTitle":"General dentist","worksFor":{"@id":BASE+"#practice"}} for d in DOCTORS]
page('doctors.html',f'Dr. Mary Rose Alon-Alon & Dr. Claire Alon-Alon Sayoc | {NAME}','Meet the dentists at Prime Care Dental in Orange Park: Dr. Mary Rose Alon-Alon, D.D.S. and Dr. Claire Alon-Alon Sayoc, D.M.D. Florida licenses and practice history from public records.',docs,[ld_business(),crumbs_ld('Our Doctors','doctors.html')]+pl)
# ================= PATIENTS =================
GAL=[('suite-306-door','The front door of Suite 306'),('reception-lobby','Reception and lobby'),('waiting-room','Waiting room seating'),('treatment-room','A treatment room')]
pat=phero('Patients','Before you <span class="it">come in.</span>','How to book, how to pay, and what the office looks like.','Patients',f'<div class="pf appt" data-tilt><div class="apc" aria-label="Illustrated appointment card"><img src="assets/logo-h-dark-on-light.svg" width="342" height="100" alt="" aria-hidden="true"><p class="ah">Appointment card</p><dl><div><dt>Patient</dt><dd class="ln2"></dd></div><div><dt>Day</dt><dd class="ln2"></dd></div><div><dt>Time</dt><dd class="ln2"></dd></div></dl><p class="af">To schedule or confirm, call <b>{PHONE}</b></p><p class="ad">{ST} · {CITY}, {REGION}</p></div></div>')
pat+=f'''<section class="sec"><div class="wrap cards" style="grid-template-columns:repeat(3,1fr)">
<article class="card" data-r data-tilt><div class="ic">{ic("phone")}</div><h3>Booking</h3><p>Call {PHONE} to schedule. You can also send a request from the <a href="contact.html#request">Contact page</a>. It opens a pre-filled email, and the office confirms the time.</p></article>
<article class="card" data-r data-tilt style="transition-delay:.08s"><div class="ic">{ic("card")}</div><h3>Payment</h3><p>Their site lists {", ".join(PAYMENT[:-2]).lower()} and {PAYMENT[-2].lower()}. Payment is expected at the time of service. If your treatment plan needs more comprehensive work, ask about financial arrangements.</p><span class="chip">From their site</span></article>
<article class="card" data-r data-tilt style="transition-delay:.16s"><div class="ic">{ic("shield")}</div><h3>Insurance</h3><p>Their website asks patients to contact the office for insurance details. Call before your visit to check your plan.</p></article></div></section>
<section class="sec dark"><div class="wrap split"><div data-r="l"><p class="kick">Financing</p><h2>CareCredit, <span class="it">when you need it.</span></h2>
<p class="lead">Prime Care Dental lists CareCredit for treatments your insurance doesn’t cover. Their site describes no-interest* financing or low minimum monthly payment options, and you can apply online.</p>
<div class="ctas" style="margin-top:24px"><a class="btn call" href="{CARECREDIT}" target="_blank" rel="noopener">Visit carecredit.com</a>{call_btn(cls="ghost",txt="Ask the office")}</div><p class="note">*Terms are set by CareCredit, not the practice.</p></div>
<div data-r="r">{week_chart()}</div></div></section>
<section class="sec"><div class="wrap"><p class="kick">Inside Suite 306</p><h2>A look <span class="it">around.</span></h2><p class="lead" style="margin-bottom:30px">The only office photos published so far. Tap one to enlarge it.</p>
<div class="gal">{''.join(f'<button type="button" data-full="assets/img/{n}.webp" data-cap="{e(c)}" aria-label="Enlarge photo: {e(c)}">{pic(n,c)}<span>{e(c)}</span></button>' for n,c in GAL)}</div></div></section>
<section class="sec paper"><div class="wrap split"><div><p class="kick">Access</p><h2>Easy to <span class="it">get to.</span></h2><ul class="list">{''.join(f'<li>{a}</li>' for a in ACCESS)}</ul><p class="note">Accessibility details as listed on Google.</p></div>
<div><p class="kick">Questions</p>{faq_html(FAQ[3:])}</div></div></section>
{cta('Call to <span class="it">book.</span>',f'{PHONE} · Monday to Wednesday 8:30–5, Thursday 8:30–12.','HELLO')}'''
page('patients.html',f'Patient Information: Payment, CareCredit & Hours | {NAME}','How to book at Prime Care Dental in Orange Park, accepted payment, CareCredit financing, insurance questions, hours and photos of the office.',pat,[ld_business(),crumbs_ld('Patients','patients.html'),faq_ld(FAQ[3:])])
# ================= REVIEWS =================
rvp=phero('Reviews',f'{RATING} stars, <span class="it">{NREV} reviews.</span>','Reviews quoted word for word from Google, plus a neighbor’s recommendation from Nextdoor.','Reviews',f'<div class="pf">{pic("waiting-room","The waiting room at Prime Care Dental",eager=True)}</div>',ctas=False)
rvp+=f'''<section class="sec"><div class="wrap"><div class="trust" style="margin:0 0 30px"><a class="tchip gbp" href="{GBP}" target="_blank" rel="noopener">{stars(RATING)} <span>{RATING} average · {NREV} reviews on Google ↗</span></a><a class="btn teal gbp" href="{GBP}" target="_blank" rel="noopener">See our Google reviews ↗</a><a class="tchip" href="{NEXTDOOR}" target="_blank" rel="noopener">Nextdoor Neighborhood Favorite 2023 &amp; 2024 ↗</a></div>
<div class="rv">{''.join(rq(r) for r in REVS[:3])}{rq(EXTRA_REV)}{''.join(rq(r) for r in REVS[3:])}
<blockquote class="rq" data-r><span class="chip">Nextdoor recommendation</span><p>Prime Care Dental: Drs Mary and Claire.</p><footer><b>K. F., Fruit Cove</b><span>Nextdoor · Jan 2022</span></footer></blockquote></div>
<p class="kick" style="margin-top:50px">What reviewers mention most</p><div class="topics">{''.join(f'<span class="chip">{t} · {n}</span>' for t,n in TOPICS)}</div><p class="note">Topics and counts as Google groups them.</p></div></section>
{cta('Join the patients <span class="it">who stay.</span>','Call the front desk, or send a request and they can call you back.','THANKS')}'''
page('reviews.html',f'Patient Reviews | {NAME}, Orange Park FL',f'{RATING}-star average from {NREV} Google reviews. Read what patients say about Prime Care Dental, Dr. Mary Rose Alon-Alon and Dr. Claire Alon-Alon Sayoc.',rvp,[ld_business(),crumbs_ld('Reviews','reviews.html')])
# ================= CONTACT =================
pill=lambda name,val,typ='checkbox': f'<label class="pill"><input type="{typ}" name="{name}" value="{val}"><span>{val}</span></label>'
con=phero('Contact','Come see us <span class="it">in Suite 306.</span>',f'{ADDR}. Inside {PLAZA} on Kingsley Avenue.','Contact',f'<div class="pf">{pic("suite-306-door","The lettered glass door of Suite 306",eager=True)}</div>')
con+=f'''<section class="sec"><div class="wrap cgrid"><div class="info" data-r="l"><dl>
<div><dt>Call</dt><dd><a class="bigtel" href="{TEL}">{PHONE}</a></dd></div>
<div><dt>Address</dt><dd>{ST}<br>{CITY}, {REGION} {ZIP}<br><a href="{DIR}" target="_blank" rel="noopener">Get directions ↗</a></dd></div>
<div><dt>Fax</dt><dd>{FAX}</dd></div><div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
<div><dt>On Google</dt><dd><a class="btn teal gbp" href="{GBP}" target="_blank" rel="noopener">Find us on Google · {RATING}★ ({NREV}) ↗</a></dd></div><div><dt>Right now</dt><dd>{status_chip()}</dd></div></dl></div>
<div class="map" data-r="r"><iframe src="{MAPEMBED}" title="Map: {NAME}, {ADDR}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
<section class="sec paper" id="request"><div class="wrap split" style="align-items:start"><div><p class="kick">Request a time</p><h2>Tell us what time <span class="it">works for you.</span></h2>
<p class="lead">This form doesn’t book anything by itself. It opens a pre-filled email to the office, and they’ll contact you to confirm. To book right away, call {PHONE}.</p>
<p class="note">Please don’t include private medical details in email. Call the office instead. To change or cancel an appointment, please call.</p>{week_chart()}</div>
<form class="form" data-mailto="{EMAIL}" data-r><div class="row"><label>Your name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<fieldset><legend>Are you a current patient?</legend>{pill('current','Yes','radio')}{pill('current','No','radio')}</fieldset>
<fieldset><legend>Preferred day(s)</legend>{''.join(pill('day',d) for d in ['Monday','Tuesday','Wednesday','Thursday'])}</fieldset>
<fieldset><legend>Preferred time</legend>{pill('time','Morning')}{pill('time','Afternoon')}</fieldset>
<label>What’s the visit for?<textarea name="reason" placeholder="For example: a cleaning and check-up, a chipped tooth, a question about veneers"></textarea></label>
<button class="btn call xl" type="submit">{ic("mail")}Create my request email</button><p class="fine">Opens your email app, addressed to {EMAIL}. Nothing is sent until you press send.</p></form></div></section>
<section class="sec"><div class="wrap"><p class="kick">FAQ</p><h2>Good to <span class="it">know.</span></h2>{faq_html(FAQ[:3]+FAQ[6:])}</div></section>'''
page('contact.html',f'Contact & Directions | {NAME}, Orange Park FL',f'Call {PHONE} or visit {ADDR}. Hours, map, directions and a request-a-time form for Prime Care Dental.',con,[ld_business(),crumbs_ld('Contact','contact.html'),faq_ld(FAQ[:3]+FAQ[6:])])
# ================= 404 / sitemap / robots / llms =================
nf=f'''<section class="nf"><div class="wrap"><p class="kick" style="justify-content:center">404</p><h1>Wrong <span class="it">door.</span></h1><p class="lead" style="margin:0 auto 28px">That page isn’t here. Suite 306 is, though.</p><div class="ctas" style="justify-content:center"><a class="btn teal" href="{REPO}">Back to home</a><a class="btn call" href="{TEL}">{ic("phone")}Call {PHONE}</a></div></div></section>'''
page('404.html',f'Page not found | {NAME}','This page could not be found.',nf)
t=(OUT/'404.html').read_text()
for a in ['assets/','favicon.ico','apple-touch-icon.png']: t=t.replace(f'"{a}',f'"{REPO}{a}')
for h,_ in NAV: t=t.replace(f'href="{h}',f'href="{REPO}{h}')
(OUT/'404.html').write_text(t)
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if h=="index.html" else h}</loc></url>' for h,_ in NAV)+'</urlset>')
(OUT/'robots.txt').write_text(f'# Design preview by RGWebD. Every page carries a noindex meta tag.\nUser-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
hrs='; '.join(f'{d}: {o+"–"+c if o else "Closed"}' for d,o,c in HOURS)
(OUT/'llms.txt').write_text(f'''# {NAME}
> General and cosmetic dental practice in Orange Park, Florida. Dentists: Dr. Mary Rose Alon-Alon, D.D.S. and Dr. Claire Alon-Alon Sayoc, D.M.D. (listed in NPPES as Angela Claire Sayoc, DMD).

This is a design preview by RGWebD, built from public sources. It isn't the practice's official website ({OLDSITE}).

## Facts
- Legal entity: {LEGAL} (Florida, incorporated April 27, 1998; active)
- Address: {ADDR} (inside {PLAZA})
- Phone: {PHONE} · Fax: {FAX} · Email (from their Nextdoor page): {EMAIL}
- Hours (Google): {hrs}. Their older website lists Thursday until 5 PM; Nextdoor lists 8:45 AM–5 PM Mon–Thu. Call to confirm.
- Google Business Profile: {GBP} (share link {GBP_SHORT})
- Rating: {RATING}/5 from {NREV} Google reviews. Nextdoor Neighborhood Favorite 2023 and 2024.
- Services (from their website): {", ".join(s[1] for s in SERVICES)}; "additional services" on request.
- Payment (from their website): cash, personal checks, money orders, most major credit cards; payment at time of service; CareCredit financing. Insurance: contact the office.
- Accessibility (Google): wheelchair-accessible entrance, parking lot and restroom.
- Booking: by phone. No live online booking. The request form on this preview only opens a pre-filled email.
- Licenses (NPPES): Dr. Mary Rose A. Alon-Alon, DDS, FL DN 14708; Dr. Angela Claire Sayoc, DMD, FL DN 24676.

## Pages
{chr(10).join(f"- [{t}]({BASE}{'' if h=='index.html' else h})" for h,t in NAV)}
''')
print('built',OUT)
