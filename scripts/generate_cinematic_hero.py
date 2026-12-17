#!/usr/bin/env python3
"""Render the profile hero using curated crops of the owner-supplied sprite sheet.

Set SPRITE_SHEET to the supplied WebP when regenerating the extracted sprites.
The committed crops make the animation reproducible without the original sheet.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import math, os
R=Path(__file__).resolve().parents[1]; OUT=R/'assets/living'; SPR=OUT/'cinematic-sprites'; SPR.mkdir(exist_ok=True)
SHEET=os.environ.get('SPRITE_SHEET'); N=90; DELAY=170
FONT=os.environ.get('ARCHIVE_FONT_BOLD','/System/Library/Fonts/Supplemental/Arial Bold.ttf')
REG=os.environ.get('ARCHIVE_FONT','/System/Library/Fonts/Supplemental/Arial.ttf')
# The robots in the right-hand cells push crates; crop before the crate boundary.
BOXES={'idle':(100,0,325,260),'hover':(555,0,790,260),'glow':(995,0,1235,260),
       'flight1':(65,260,350,510),'flight2':(500,260,800,510),
       'command':(550,510,800,765),'gesture':(1000,510,1240,765),
       'cast':(1000,765,1360,1020),'cast2':(1450,765,1800,1020),
       'hold':(90,1020,335,1280),'hold2':(990,1020,1280,1280),
       'botfly1':(65,1290,315,1529),'botfly2':(345,1290,650,1529),
       'push1':(1370,1310,1550,1529),'push2':(1705,1310,1885,1529)}
def extract():
 if not SHEET:return
 sheet=Image.open(SHEET).convert('RGBA')
 for name,box in BOXES.items():
  im=sheet.crop(box); px=im.load()
  for y in range(im.height):
   for x in range(im.width):
    r,g,b,a=px[x,y]
    if a<90: px[x,y]=(0,0,0,0)
  # Retain the hand, remove the crate and stray pale artifacts beyond it.
  if name.startswith('push'):
   mask=Image.new('L',im.size,255); md=ImageDraw.Draw(mask)
   md.polygon([(150,0),(im.width,0),(im.width,im.height),(150,im.height),(150,142),(175,142),(175,117),(150,117)],fill=0)
   from PIL import ImageChops
   im.putalpha(ImageChops.multiply(im.getchannel('A'),mask))
  im=im.crop(im.getchannel('A').getbbox()); im.save(SPR/(name+'.png'))
extract()
P={name:Image.open(SPR/(name+'.png')).convert('RGBA') for name in BOXES}
def scaled(name,height):
 im=P[name];return im.resize((round(im.width*height/im.height),height),Image.Resampling.LANCZOS)
def sprite_transition(name1,name2,height,amount):
 """Crossfade poses in a fixed box so changes do not jump with crop size."""
 width=int(height*1.45)
 def layer(name):
  sprite=scaled(name,height); canvas=Image.new('RGBA',(width,height))
  canvas.alpha_composite(sprite,((width-sprite.width)//2,0));return canvas
 return Image.blend(layer(name1),layer(name2),amount)
def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def render(theme,mobile,i,still=False):
 w,h=(600,480) if mobile else (1200,460); light=theme=='light'; bg=(225,231,222) if light else (10,18,17); ink=(27,45,36) if light else (226,239,224); muted=(73,101,82) if light else (135,170,148)
 im=Image.new('RGBA',(w,h),bg+(255,)); d=ImageDraw.Draw(im)
 # Restrained drafting grid with an illustrated machine in the background.
 grid=(185,200,184,100) if light else (32,58,47,110)
 for x in range(0,w,50):d.line((x,0,x,h),fill=grid,width=1)
 for y in range(0,h,50):d.line((0,y,w,y),fill=grid,width=1)
 art=Image.open(R/'assets/illustrations/01-careerpilot.webp').convert('RGBA'); art.thumbnail((int(w*.58),int(h*.8)),Image.Resampling.LANCZOS); art.putalpha(35 if light else 52); im.alpha_composite(art,(w-art.width-10,h-art.height-25)); d=ImageDraw.Draw(im)
 t=i/(N-1)
 # Identity is fixed throughout the loop and in the reduced-motion still.
 x=38 if mobile else 80; y=175 if mobile else 160
 fs=53 if mobile else 75; title=ImageFont.truetype(FONT,fs)
 for line,dy in [('Manpreet',0),('Singh',fs+8)]:
  d.text((x+2,y+dy+3),line,font=title,fill=(0,0,0,100));d.text((x,y+dy),line,font=title,fill=ink)
 d.text((25,22),'LIVING ENGINEERING ARCHIVE',font=ImageFont.truetype(FONT,14 if mobile else 17),fill=muted)
 d.text((25,h-31),'SOFTWARE SYSTEMS  /  AI  /  RESEARCH',font=ImageFont.truetype(REG,12 if mobile else 15),fill=muted)
 # One curious helper rises from below while the sorcerer is away.
 if not still:
  peek=ease((t-.35)/.10)*(1-ease((t-.61)/.09))
  if peek>0:
   bot=scaled('botfly1',95 if mobile else 125)
   bx=w-bot.width-30; by=round(h-peek*(bot.height*.82))
   im.alpha_composite(bot,(bx,by)); d=ImageDraw.Draw(im)
   if .48<t<.56:
    d.ellipse((bx+bot.width-20,by-12,bx+bot.width-16,by-8),fill=muted)
 # The sprite leaves to the right and returns; idle at both loop boundaries.
 if still: current,nxt,mix='idle','idle',0
 elif t>=1: current,nxt,mix='idle','idle',0
 else:
  keys=[(0,'idle'),(.13,'hover'),(.23,'glow'),(.30,'flight1'),(.40,'flight2'),(.58,'flight2'),(.67,'flight1'),(.77,'hover'),(.88,'idle'),(1,'idle')]
  for (a,current),(b,nxt) in zip(keys,keys[1:]):
   if a<=t<b:
    mix=ease((t-(b-.045))/.045);break
 hero=sprite_transition(current,nxt,165 if mobile else 230,mix).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 away=0 if still else ease((t-.24)/.13)*(1-ease((t-.62)/.15))
 hx=round(w-hero.width-18+away*(hero.width+45)); hy=round(32+5*math.sin(t*math.tau*2)-away*55)
 if not still and (.20<t<.38 or .59<t<.80):
  # Small particles trail the flight arc; the title is never covered.
  d=ImageDraw.Draw(im)
  for j in range(4):
   px=hx+hero.width//3-j*13; py=hy+hero.height//2+j*5+round(3*math.sin(t*math.tau*3+j))
   if px>w*.60:d.ellipse((px-2,py-2,px+2,py+2),fill=(100,195,130,180))
 im.alpha_composite(hero,(hx,hy))
 result=im.convert('RGB')
 return result
for theme in ('dark','light'):
 for mobile in (False,True):
  key=('mobile' if mobile else 'desktop')+'-'+theme
  frames=[render(theme,mobile,i) for i in range(N)]
  if not mobile: frames=[f.resize((900,345),Image.Resampling.LANCZOS) for f in frames]
  pal=frames[28].quantize(colors=128,method=Image.Quantize.MEDIANCUT); frames=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
  frames[0].save(OUT/f'hero-{key}.gif',save_all=True,append_images=frames[1:],duration=DELAY,loop=0,optimize=True,disposal=1)
  render(theme,mobile,0,True).save(OUT/f'hero-{key}-static.webp','WEBP',quality=90,method=6)
