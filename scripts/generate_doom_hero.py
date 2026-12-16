#!/usr/bin/env python3
"""Render a layered pixel-art hero as looping GIFs and settled stills."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math, os

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/living'
FONT=os.environ.get('ARCHIVE_FONT_BOLD','/System/Library/Fonts/Supplemental/Arial Bold.ttf')
N=48

def robot(t):
    """Draw a robot at 3x scale with separately articulated legs and arms."""
    im=Image.new('RGBA',(84,90)); d=ImageDraw.Draw(im); silver='#b4c6c2'; shade='#617673'; edge='#253d39'; green='#76d4a1'
    step=math.sin(t*math.tau*2)
    d.polygon([(19,55),(32,55),(31+int(step*6),75),(20+int(step*6),75)],fill=shade,outline=edge,width=2)
    d.polygon([(42,55),(54,55),(57-int(step*6),75),(45-int(step*6),75)],fill=silver,outline=edge,width=2)
    d.rectangle((16,29,57,57),fill=shade,outline=edge,width=2);d.rectangle((21,33,52,49),fill=silver,outline=edge,width=2)
    d.rectangle((23,7,51,30),fill=silver,outline=edge,width=2);d.rectangle((27,14,47,19),fill=edge);d.rectangle((30,15,34,17),fill=green);d.rectangle((40,15,44,17),fill=green)
    d.polygon([(55,33),(65,29),(78,22+int(step*2)),(80,28+int(step*2)),(64,39),(55,44)],fill=silver,outline=edge)
    d.polygon([(18,35),(10,31),(6,49),(12,52),(23,43)],fill=shade,outline=edge)
    if step>0: d.polygon([(25,76),(31,88),(35,76)],fill='#ffba70')
    else: d.polygon([(46,76),(52,88),(56,76)],fill='#a7f4bd')
    return im

# Crops from the user-provided sprite sheet. The chosen sequence alternates
# cape/hover frames, casting poses, and a raised-arm command pose.
SPRITES=[Image.open(OUT/'doom-sprites'/f'{i:02d}.png').convert('RGBA') for i in range(9)]
def doom(t, settled=False):
    if settled: index=6
    elif t < .20: index=(int(t*20)%3)
    elif t < .65: index=3+int(t*12)%2
    else: index=5+int(t*8)%4
    return SPRITES[index]

def frame(theme,mobile,i,settled=False):
    w,h=(600,430) if mobile else (1200,420); light=theme=='light'; bg='#eaece4' if light else '#0c1514'; ink='#1b3028' if light else '#eaf2e9'; grid='#cbd8ca' if light else '#203632'
    im=Image.new('RGBA',(w,h),bg);d=ImageDraw.Draw(im)
    for x in range(0,w,48):d.line((x,0,x,h),fill=grid)
    for y in range(0,h,48):d.line((0,y,w,y),fill=grid)
    t=i/N; progress=1 if settled else min(1,max(0,(t-.08)/.50)); progress=progress*progress*(3-2*progress)
    scale=.62 if mobile else 1; namex=(110+70*progress) if mobile else (210+200*progress); namey=220 if mobile else 210
    f=ImageFont.truetype(FONT,56 if mobile else 80)
    d.text((int(namex),namey),'Manpreet',font=f,fill=ink,anchor='lm');d.text((int(namex),namey+62 if mobile else namey+90),'Singh',font=f,fill=ink,anchor='lm')
    d.text((24,20),'LIVING ENGINEERING ARCHIVE',font=ImageFont.truetype(FONT,14 if mobile else 16),fill=ink)
    d.text((24,h-35),'SOFTWARE SYSTEMS  /  AI  /  RESEARCH',font=ImageFont.truetype(FONT,12 if mobile else 15),fill=ink)
    if not settled:
        # The robots move with and press against the name block throughout the push.
        for j in range(2):
            sprite=robot((t+j*.23)%1); sprite=sprite.resize((54,58) if mobile else (75,80),Image.Resampling.NEAREST)
            im.alpha_composite(sprite,(int(namex-(55 if mobile else 77)),int(namey-35+j*(42 if mobile else 54)+4*math.sin(t*math.tau*2+j))))
    sprite=doom(t,settled); sprite=sprite.resize((108,122) if mobile else (150,169),Image.Resampling.NEAREST)
    target=(w-140 if mobile else w-200); entrance=1 if settled else min(1,t/.16); dx=int(target+(1-entrance)*180);dy=int(53+7*math.sin(t*math.tau))
    im.alpha_composite(sprite,(dx,dy));d=ImageDraw.Draw(im)
    if not settled:
        x1=dx+(92 if mobile else 134);y1=dy+(40 if mobile else 55);x2=int(namex+(150 if mobile else 235));y2=int(namey-16)
        d.line((x1,y1,(x1+x2)//2,y1+int(12*math.sin(t*math.tau*3)),x2,y2),fill='#4bc87c',width=3)
        d.ellipse((x2-5,y2-5,x2+5,y2+5),fill='#c7ffd5')
    return im.convert('RGB')

for theme in ('dark','light'):
    for mobile in (False,True):
        key=('mobile' if mobile else 'desktop')+'-'+theme
        images=[frame(theme,mobile,i) for i in range(N)]
        palette=images[20].quantize(colors=128,method=Image.Quantize.MEDIANCUT)
        images=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in images]
        images[0].save(OUT/f'hero-{key}.gif',save_all=True,append_images=images[1:],duration=125,loop=0,optimize=True,disposal=1)
        frame(theme,mobile,0,True).save(OUT/f'hero-{key}-static.webp','WEBP',quality=90,method=6)
