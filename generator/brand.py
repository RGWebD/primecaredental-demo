"""Prime Care Dental — new vector mark (arched 'Suite 306' window + tooth) and lockups. Text → paths."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg, math, sys
from PIL import Image
from pathlib import Path
G=Path(__file__).parent; B=G/'brand'; B.mkdir(exist_ok=True)
INK='#23170F'; MOCHA='#5A3A28'; GOLD='#C9A464'; GOLD2='#E6CB8E'; CREAM='#F7F0E3'; ENAMEL='#FFFDF8'; TEAL='#1F6F68'; FOAM='#BFE3D8'
SF='/usr/share/fonts/truetype/sand-box/google/'
BR=instantiateVariableFont(TTFont(SF+'Bricolage Grotesque/BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf'),{'wght':760,'wdth':80,'opsz':96})
IT=instantiateVariableFont(TTFont(SF+'Inter Tight/InterTight-VariableFont_wght.ttf'),{'wght':600})
IS=TTFont(SF+'Instrument Serif/InstrumentSerif-Italic.ttf')
def glyph(f,ch,size,x,y,rot=0):
    gs=f.getGlyphSet(); g=f.getBestCmap()[ord(ch)]; sc=size/f['head'].unitsPerEm
    adv=f['hmtx'][g][0]*sc
    pen=SVGPathPen(gs)
    if rot:
        c,s=math.cos(rot),math.sin(rot)
        # rotate around glyph centre-bottom (x,y)
        tp=TransformPen(pen,(sc*c,sc*s,sc*s,-sc*c,x-adv/2*c,y-adv/2*s))
    else: tp=TransformPen(pen,(sc,0,0,-sc,x,y))
    gs[g].draw(tp); return pen.getCommands(),adv
def text_path(f,s,size,x=0,y=0,track=0):
    d=[];cx=x
    for ch in s:
        if ch==' ': cx+=size*.26+track; continue
        p,a=glyph(f,ch,size,cx,y); d.append(p); cx+=a+track
    return ' '.join(d),cx-track
def arc_text(f,s,size,cx,cy,r,track=0):
    """glyphs on an upward arc (centre cx,cy, radius r), like the door lettering"""
    gs=f.getGlyphSet(); cm=f.getBestCmap(); sc=size/f['head'].unitsPerEm
    advs=[(size*.26 if ch==' ' else f['hmtx'][cm[ord(ch)]][0]*sc)+track for ch in s]
    tot=sum(advs)-track; ang=-math.pi/2-tot/2/r; d=[]
    for ch,a in zip(s,advs):
        mid=ang+(a-track)/2/r
        if ch!=' ':
            x=cx+r*math.cos(mid); y=cy+r*math.sin(mid); rot=mid+math.pi/2
            p,_=glyph(f,ch,size,x,y,rot); d.append(p)
        ang+=a/r
    return ' '.join(d)
# tooth silhouette (filled) in a 100x100 box
TOOTH='M31 14C18.5 14 11.5 24.5 13.4 38.5C15 50.6 21.4 58 23.6 71.5C25.4 82.8 28.6 90 34.2 90C40.4 90 41.6 79.6 43.6 70.4C44.8 64.8 47 62.2 50 62.2C53 62.2 55.2 64.8 56.4 70.4C58.4 79.6 59.6 90 65.8 90C71.4 90 74.6 82.8 76.4 71.5C78.6 58 85 50.6 86.6 38.5C88.5 24.5 81.5 14 69 14C61 14 56.5 18.6 50 18.6C43.5 18.6 39 14 31 14Z'
SPARK='M0-10C1 -3 3 -1 10 0C3 1 1 3 0 10C-1 3 -3 1 -10 0C-3 -1 -1 -3 0 -10Z'
ARCH='M8 96V44A42 42 0 0 1 92 44V96Z'   # the arched window/door shape
def emblem(bg=INK,tooth=GOLD,spark=ENAMEL,rim=GOLD2,bold=False):
    rw=4.2 if bold else 2.6
    return f'''<path d="{ARCH}" fill="{bg}"/><path d="M14 96V44.5A36 36 0 0 1 86 44.5V96" fill="none" stroke="{rim}" stroke-width="{rw}" opacity=".9"/>
<g transform="translate(50 60) scale({.5 if bold else .46}) translate(-50 -52)"><path d="{TOOTH}" fill="{tooth}"/></g>
<g transform="translate({60 if bold else 59.5} {47 if bold else 48.5}) scale({.62 if bold else .5})"><path d="{SPARK}" fill="{spark}"/></g>'''
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
# horizontal lockup
pc,w1=text_path(BR,'Prime Care',54,116,58)
dn,w2=text_path(IT,'DENTAL · ORANGE PARK',13.5,118,86,track=3.4)
W=int(max(w1,w2))+6
def lockup(word=INK,sub=TEAL,emb={}):
    return svg(W,100,f'<g>{emblem(**emb)}</g><path d="{pc}" fill="{word}"/><path d="{dn}" fill="{sub}"/>')
(B/'logo-h-dark-on-light.svg').write_text(lockup())
(B/'logo-h-light-on-dark.svg').write_text(lockup(word=ENAMEL,sub=GOLD2,emb=dict(bg=MOCHA)))
(B/'logo-h-1color.svg').write_text(lockup(word=INK,sub=INK,emb=dict(bg=INK,tooth=CREAM,spark=INK,rim=CREAM)))
# stacked: arched "PRIME CARE" over emblem, "DENTAL" below (echoes the Suite 306 door)
SW=320
arc=arc_text(BR,'PRIME CARE',38,SW/2,206,132,track=3)
dn2,w4=text_path(BR,'DENTAL',40,0,0,track=5)
stack=f'<path d="{arc}" fill="{INK}"/><g transform="translate({SW/2-55} 84) scale(1.1)">{emblem()}</g><path transform="translate({(SW-w4)/2} 236)" d="{dn2}" fill="{INK}"/>'
(B/'logo-stacked.svg').write_text(svg(SW,246,stack))
(B/'emblem.svg').write_text(svg(100,100,emblem()))
(B/'emblem-light.svg').write_text(svg(100,100,emblem(bg=CREAM,tooth=MOCHA,spark=GOLD,rim=GOLD)))
fav=svg(100,100,emblem(bold=True))
(B/'favicon.svg').write_text(fav)
for s in (16,32,180,512):
    cairosvg.svg2png(bytestring=fav.encode(),write_to=str(B/f'fav-{s}.png'),output_width=s,output_height=s)
Image.open(B/'fav-512.png').save(B/'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
inner=lambda f: open(B/f).read().split('>',1)[1].rsplit('<',1)[0]
sheet=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="900" viewBox="0 0 1400 900"><rect width="1400" height="900" fill="{CREAM}"/>
<g transform="translate(70 70) scale(1.5)">{inner("logo-h-dark-on-light.svg")}</g>
<rect x="740" y="40" width="620" height="260" rx="24" fill="{INK}"/><g transform="translate(780 110) scale(1.3)">{inner("logo-h-light-on-dark.svg")}</g>
<g transform="translate(70 340) scale(1.1)">{inner("logo-stacked.svg")}</g>
<g transform="translate(500 380) scale(1.8)">{emblem()}</g><g transform="translate(720 380) scale(1.8)">{emblem(bg=CREAM,tooth=MOCHA,spark=GOLD,rim=GOLD)}</g>
<g transform="translate(940 380) scale(1.8)">{emblem(bg=INK,tooth=CREAM,spark=INK,rim=CREAM)}</g>
<g transform="translate(1160 380) scale(.32)">{emblem(bold=True)}</g><g transform="translate(1210 380) scale(.16)">{emblem(bold=True)}</g>
{''.join(f'<rect x="{70+i*190}" y="700" width="170" height="110" rx="16" fill="{c}" stroke="#0002"/><text x="{78+i*190}" y="840" font-family="monospace" font-size="17" fill="#222">{n} {c}</text>' for i,(n,c) in enumerate([("Espresso",INK),("Mocha",MOCHA),("Champagne",GOLD),("Gilt",GOLD2),("Cream",CREAM),("Lagoon",TEAL),("Seafoam",FOAM)]))}
</svg>'''
(B/'sheet.svg').write_text(sheet); cairosvg.svg2png(bytestring=sheet.encode(),write_to=str(G.parent/(sys.argv[1] if len(sys.argv)>1 else 'logo_sheet_v1.png')))
print('W',W)
# etched door lettering for the intro (white, like the real Suite 306 door) — text to paths
EW=400
a=arc_text(BR,'PRIME CARE',46,EW/2,330,190,track=4)
dn3,w5=text_path(BR,'DENTAL',46,0,0,track=6)
n1,w6=text_path(IT,'DR. MARY ROSE ALON-ALON',14,0,0,track=1.6)
n2,w7=text_path(IT,'DR. CLAIRE ALON-ALON SAYOC',14,0,0,track=1.6)
g1,w8=text_path(IT,'GENERAL & COSMETIC DENTISTRY',13,0,0,track=2)
num,w9=text_path(BR,'306',34,0,0,track=2)
etch=f'''<ellipse cx="{EW/2}" cy="58" rx="54" ry="28" fill="none" stroke="#fff" stroke-width="3.5"/><path transform="translate({(EW-w9)/2} 70)" d="{num}" fill="#fff"/>
<path d="{a}" fill="#fff"/><path transform="translate({(EW-w5)/2} 236)" d="{dn3}" fill="#fff"/>
<path transform="translate({(EW-w6)/2} 292)" d="{n1}" fill="#fff"/><path transform="translate({(EW-w7)/2} 316)" d="{n2}" fill="#fff"/>
<path transform="translate({(EW-w8)/2} 360)" d="{g1}" fill="#fff" opacity=".9"/>'''
(B/'door-etch.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {EW} 380" class="etch" aria-hidden="true">{etch}</svg>')
