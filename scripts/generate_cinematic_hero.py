#!/usr/bin/env python3
"""Render the profile hero using curated crops of the owner-supplied sprite sheet.

Set SPRITE_SHEET to the supplied WebP when regenerating the extracted sprites.
The committed crops make the animation reproducible without the original sheet.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import math, os
R=Path(__file__).resolve().parents[1]; OUT=R/'assets/living'; SPR=OUT/'cinematic-sprites'; SPR.mkdir(exist_ok=True)
SHEET=os.environ.get('SPRITE_SHEET'); N=64; DELAY=170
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
 t=i/(N-1); motion=1 if still else ease((t-.19)/.43); entrance=1 if still else ease(t/.18)
 # Move and then settle a single rigid two-line typographic group.
 x=int((105 if mobile else 210)+(55 if mobile else 140)*motion); y=225 if mobile else 175
 fs=53 if mobile else 75; title=ImageFont.truetype(FONT,fs)
 for line,dy in [('Manpreet',0),('Singh',fs+8)]:
  d.text((x+2,y+dy+3),line,font=title,fill=(0,0,0,100));d.text((x,y+dy),line,font=title,fill=ink)
 d.text((25,22),'LIVING ENGINEERING ARCHIVE',font=ImageFont.truetype(FONT,14 if mobile else 17),fill=muted)
 d.text((25,h-31),'SOFTWARE SYSTEMS  /  AI  /  RESEARCH',font=ImageFont.truetype(REG,12 if mobile else 15),fill=muted)
 # Separate robot layers: entrance, three pushers, then a readable hold.
 if not still:
  appear=ease((t-.10)/.14)
  for j in range(3):
   phase=(i//4+j)%2; name=('botfly1','botfly2')[phase] if t<.22 else ('push1','push2')[phase]
   bot=scaled(name,60 if mobile else 84); bx=int(x-(bot.width*.90)-(1-appear)*(70+j*20)); by=int(y-4+j*(37 if mobile else 53)+3*math.sin(i*.4+j)); im.alpha_composite(bot,(bx,by))
 # Sorcerer enters and changes between flight, idle, command, cast, and hold.
 if still: pose='hold2'
 elif t<.15: pose=('flight1','flight2')[(i//4)%2]
 elif t<.27: pose=('idle','hover','glow')[(i//4)%3]
 elif t<.65: pose=('command','gesture','cast','cast2')[(i//5)%4]
 else: pose=('hold','hold2')[(i//9)%2]
 hero=scaled(pose,147 if mobile else 205); hx=int(w-hero.width-25+(1-entrance)*hero.width); hy=int(40+5*math.sin(i*.2));im.alpha_composite(hero,(hx,hy))
 if not still and .25<t<.73:
  d=ImageDraw.Draw(im); start=(hx+hero.width//4,hy+hero.height//2); end=(x+int(fs*2.9),y+fs//2); mid=((start[0]+end[0])//2,(start[1]+end[1])//2+int(10*math.sin(i*.6)))
  d.line((start,mid,end),fill=(94,225,131,205),width=2 if mobile else 3);d.ellipse((end[0]-4,end[1]-4,end[0]+4,end[1]+4),fill=(200,255,210,230))
 result=im.convert('RGB')
 if not still:
  # Fade the complete scene at the loop boundary, avoiding a jump back to entry.
  opacity=min(1.0,t/.08,(1-t)/.08)
  result=Image.blend(Image.new('RGB',(w,h),bg),result,max(0.0,opacity))
 return result
for theme in ('dark','light'):
 for mobile in (False,True):
  key=('mobile' if mobile else 'desktop')+'-'+theme
  frames=[render(theme,mobile,i) for i in range(N)]
  if not mobile: frames=[f.resize((900,345),Image.Resampling.LANCZOS) for f in frames]
  pal=frames[28].quantize(colors=128,method=Image.Quantize.MEDIANCUT); frames=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
  frames[0].save(OUT/f'hero-{key}.gif',save_all=True,append_images=frames[1:],duration=DELAY,loop=0,optimize=True,disposal=1)
  render(theme,mobile,0,True).save(OUT/f'hero-{key}-static.webp','WEBP',quality=90,method=6)
