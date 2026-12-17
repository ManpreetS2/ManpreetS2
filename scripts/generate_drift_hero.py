"""Composite supplied garage, car and smoke crops into the profile hero."""
from pathlib import Path
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageChops

OUT = Path(__file__).resolve().parents[1] / 'assets/living'
SOURCE = OUT / 'drift'
FONT = os.getenv('ARCHIVE_FONT_BOLD', '/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf')
cars = [Image.open(SOURCE / f'car{i}.webp').convert('RGBA') for i in range(5)]
smoke = [Image.open(SOURCE / f'smoke{i}.webp').convert('RGBA') for i in range(16)]
garage = Image.open(SOURCE / 'garage.webp').convert('RGB')
randomizer = random.Random(37)

def run(mobile, light):
    w, h = (500, 266) if mobile else (740, 247)
    background = ImageOps.fit(garage, (w, h), method=Image.Resampling.LANCZOS)
    background = Image.blend(background, Image.new('RGB', (w,h), '#8daabe' if light else '#05101c'), .13 if light else .26)
    name = 'Manpreet Singh'
    font = ImageFont.truetype(FONT, round(w*.082))
    letters = Image.new('L', (w,h))
    ImageDraw.Draw(letters).text((w//2,round(h*.66)),name,font=font,anchor='mm',fill=255)
    chunks = [(x,y,randomizer.random(),randomizer.uniform(-24,24)) for y in range(0,h,4) for x in range(0,w,5) if letters.crop((x,y,x+5,y+4)).getbbox()]
    def cloud(dst, idx, cx, cy, width, opacity):
        p = smoke[idx]
        p = p.resize((width,max(1,round(width*p.height/p.width))),Image.Resampling.NEAREST)
        p.putalpha(p.getchannel('A').point(lambda x: round(x*opacity)))
        dst.alpha_composite(p,(round(cx-p.width/2),round(cy-p.height/2)))
    def path(t):
        u=max(0,min(1,t/4.1))
        return (-.18+1.37*u)*w, h*(.70+.16*math.sin(math.pi*u))
    def render(t, still=False):
        im=background.convert('RGBA')
        vapor=Image.new('RGBA',im.size)
        if not still:
            for j in range(1,17):
                born=.21*j
                age=t-born
                if 0<=age<4:
                    cx,cy=path(born)
                    cloud(vapor,min(15,int(age*4)),cx-w*.095-age*7,cy-age*17,round(w*(.026+age*.058)),.6*(1-age/4)**.55)
        if still or 3.95<t<10:
            phase=5.8 if still else t
            dissolve=max(0,min(1,(phase-7.65)/2.25))
            # The trailing plume sweeps over the letter mask, then breaks into wisps.
            curtain=max(0,min(1,(phase-3.95)/1.6))
            for j in range(5):
                cloud(vapor,min(15,int(7+dissolve*9)),w*(.23+j*.135),h*.66+math.sin(phase*2+j)*13,round(w*.23),.22*(1-dissolve))
            mask=Image.new('L',im.size)
            for x,y,seed,wind in chunks:
                threshold=.67*x/w+.33*seed
                if curtain<threshold or dissolve>seed+.21: continue
                drift=max(0,dissolve-seed*.58)
                mask.paste(letters.crop((x,y,x+5,y+4)),(round(x+wind*drift),round(y-44*drift)))
            ink=Image.new('RGBA',im.size,'#f1f8ff')
            ink.putalpha(mask)
            im.alpha_composite(ink)
        im.alpha_composite(vapor)
        if not still and t<4.1:
            cx,cy=path(t)
            idx=0 if t<.65 else 1 if t<1.15 else 2 if t<1.65 else 3 if t<2.5 else 2 if t<2.85 else 1 if t<3.13 else 4
            p=cars[idx]
            width=round(w*(.32 if mobile else .28)*(1+.09*math.sin(math.pi*t/4.1)))
            p=p.resize((width,round(width*p.height/p.width)),Image.Resampling.LANCZOS)
            shade=Image.new('RGBA',im.size)
            ImageDraw.Draw(shade).ellipse((cx-width*.50,cy-9,cx+width*.50,cy+5),fill=(0,0,0,120))
            im.alpha_composite(shade)
            im.alpha_composite(p,(round(cx-width/2),round(cy-p.height)))
        return im.convert('RGB')
    key=f'hero-{"mobile" if mobile else "desktop"}-{"light" if light else "dark"}'
    frames=[render(i*.14) for i in range(76)]
    palette=frames[41].quantize(colors=96)
    frames=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
    frames[0].save(OUT/f'{key}.gif',save_all=True,append_images=frames[1:],duration=140,loop=0,optimize=True,disposal=1)
    render(5.8,True).save(OUT/f'{key}-static.webp',quality=90)

if __name__=='__main__':
    for mobile in (False, True):
        for light in (False, True):
            run(mobile,light)
