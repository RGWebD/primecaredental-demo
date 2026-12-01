"""Curate the 4 real photos → sitegen/img/*.webp (blurs + crops documented in notes)."""
from PIL import Image, ImageFilter, ImageDraw
from pathlib import Path
R=Path(__file__).parent.parent/'raw'; O=Path(__file__).parent/'img'; O.mkdir(exist_ok=True)
def fblur(im,box,radius=28,feather=24,ellipse=False,passes=2):
    x0,y0,x1,y1=box; b=im
    for _ in range(passes): b=b.filter(ImageFilter.GaussianBlur(radius))
    m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    (d.ellipse if ellipse else d.rounded_rectangle)(box,fill=255,**({} if ellipse else {'radius':30}))
    m=m.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(b,im,m)
# front door: crop to the lettering
d=Image.open(R/'nd02.jpg').convert('RGB')
d=d.crop((0,0,1440,975)); d.save(O/'suite-306-door.webp',quality=84)  # ends above the photographer's reflection + COVID sign
# lobby: blur tiny person at reception window + small printed sign on console
l=Image.open(R/'nd01.jpg').convert('RGB')
sx=1440/540
l=fblur(l,(0,int(360*sx),int(40*sx),int(430*sx)),radius=18,feather=14)
l=fblur(l,(int(128*sx),int(455*sx),int(170*sx),int(505*sx)),radius=10,feather=10)
l.save(O/'reception-lobby.webp',quality=82)
# operatory (750x1000, card only)
op=Image.open(R/'lp'/'l02.jpg').convert('RGB'); op.save(O/'treatment-room.webp',quality=86)
# waiting chairs: drop the black table in the foreground
w=Image.open(R/'lp'/'l03.jpg').convert('RGB').crop((0,0,750,770)); w.save(O/'waiting-room.webp',quality=86)
# neutralize warm/yellow indoor light: partial gray-world white balance (colour correction only, no content change)
from PIL import ImageStat, ImageEnhance
def cool_wb(path,strength=.6,q=86):
    im=Image.open(path).convert('RGB'); r,g,b=ImageStat.Stat(im).mean; gm=(r+g+b)/3
    k=[1+strength*(gm/c-1) for c in (r,g,b)]
    ch=[c.point(lambda v,kk=kk:min(255,int(v*kk+.5))) for c,kk in zip(im.split(),k)]
    im=Image.merge('RGB',ch); im=ImageEnhance.Brightness(im).enhance(1.04)
    im.save(path,quality=q)
for f in sorted(O.glob('*.webp')): cool_wb(f)
for f in sorted(O.glob('*.webp')): print(f.name, Image.open(f).size, [round(x) for x in ImageStat.Stat(Image.open(f)).mean])
