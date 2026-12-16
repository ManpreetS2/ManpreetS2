#!/usr/bin/env python3
"""Generate the Living Engineering Archive display assets from archived sources."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import math

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/living'
OUT.mkdir(exist_ok=True)
FONT = '/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def font(size, bold=False): return ImageFont.truetype(BOLD if bold else FONT, size)
def save(im, name): im.save(OUT / name, 'WEBP', quality=87, method=6)
def gif(frames, name):
    palette=frames[0].quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    indexed=[frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    indexed[0].save(OUT / name, save_all=True, append_images=indexed[1:], duration=140, loop=0, optimize=True, disposal=1)
def text(d, xy, value, size, color, bold=False, anchor=None): d.text(xy, value, fill=color, font=font(size,bold), anchor=anchor)
def hero(theme, mobile, frame):
    w,h=(600,620) if mobile else (1200,453)
    src=Image.open(OUT/'hero-source.webp').convert('RGB')
    if mobile:
        im=Image.new('RGB',(w,h),(14,15,17)); im.paste(src.resize((860,325),Image.Resampling.LANCZOS),(-210,295))
    else: im=src.copy()
    if theme=='light':
        veil=Image.new('RGB',im.size,(237,235,229)); im=Image.blend(im,veil,.73)
    overlay=Image.new('RGBA',im.size); od=ImageDraw.Draw(overlay)
    # A moving refracted highlight is confined to the optical assembly.
    t=2*math.pi*frame/24; cx,cy=((343,424) if mobile else (685,210)); x=cx+45*math.cos(t); y=cy+35*math.sin(t)
    od.ellipse((x-23,y-23,x+23,y+23),fill=(255,180,80,95)); overlay=overlay.filter(ImageFilter.GaussianBlur(16)); im=Image.alpha_composite(im.convert('RGBA'),overlay)
    d=ImageDraw.Draw(im); ink='#f5f3ed' if theme=='dark' else '#222629'; muted='#b7b9b6' if theme=='dark' else '#535b5c'
    text(d,(44,40),'LIVING ENGINEERING ARCHIVE',17,muted,True)
    text(d,(42,100),'Manpreet',65 if mobile else 72,ink,True)
    text(d,(42,174),'Singh',65 if mobile else 72,ink,True)
    text(d,(46,271),'SOFTWARE SYSTEMS  /  AI  /  RESEARCH',16,muted)
    return im.convert('RGB')
PROJECTS=[('01','CareerPilot','Human-reviewed application research'),('02','EquityTrace','Transparent financial research'),('03','R.E.A.C.T.','Exploratory controller research'),('04','StrikeCaller','Spoken martial arts training'),('05','System Down Simulator','Practice incident response'),('06','PagePulse','Evidence-backed webpage monitoring'),('07','IntegrationLab','OAuth, webhook and API diagnostics')]
def card(i,theme,frame=0):
    num,title,desc=PROJECTS[i]; w,h=800,610; bg='#15191b' if theme=='dark' else '#eeeae3'; ink='#f2f1ec' if theme=='dark' else '#202628'; muted='#aab1af' if theme=='dark' else '#596261'
    im=Image.new('RGB',(w,h),bg); art=Image.open(next((ROOT/'assets/illustrations').glob(num+'-*'))).convert('RGB').resize((760,428),Image.Resampling.LANCZOS); im.paste(art,(20,20)); d=ImageDraw.Draw(im)
    if i in (0,2):
        x=80+int(640*frame/23); d.line((x,32,x,432),fill='#eaa166',width=2)
    text(d,(24,466),num+'   /   SELECTED SYSTEM',15,muted,True); text(d,(24,496),title,35,ink,True); text(d,(24,556),desc,21,muted)
    return im
TECH=['Python','TypeScript','React','FastAPI','Node.js','SQL','DuckDB','SQLite','Polars','Vite']
def stack(theme,mobile,frame):
    w,h=(600,420) if mobile else (1200,250); bg='#15191b' if theme=='dark' else '#eeeae3'; ink='#eeeae3' if theme=='dark' else '#202628'; muted='#aab1af' if theme=='dark' else '#596261'
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);text(d,(30,26),'CRAFT  /  STACK',19,ink,True)
    cols=2 if mobile else 5; rows=5 if mobile else 2
    for i,name in enumerate(TECH):
        col=i%cols; row=i//cols; x=30+col*((w-60)//cols); y=92+row*(60 if mobile else 65)
        d.ellipse((x,y+3,x+12,y+15),outline='#b76c3b',width=2);text(d,(x+22,y-2),name,23,ink,True)
    y=h-30; d.line((30,y,w-30,y),fill='#5e5148',width=2); x=30+int((w-60)*frame/23); d.ellipse((x-6,y-6,x+6,y+6),fill='#e5a06c')
    return im
for theme in ('dark','light'):
    for mobile in (False,True):
        key=('mobile' if mobile else 'desktop')+'-'+theme
        frames=[hero(theme,mobile,i) for i in range(24)]; save(frames[0],f'hero-{key}-static.webp'); gif(frames,f'hero-{key}.gif')
        frames=[stack(theme,mobile,i) for i in range(24)]; save(frames[0],f'stack-{key}-static.webp'); gif(frames,f'stack-{key}.gif')
    for i in range(7):
        im=card(i,theme); save(im,f'{PROJECTS[i][0]}-{theme}-static.webp')
        if i in (0,2): gif([card(i,theme,j) for j in range(24)],f'{PROJECTS[i][0]}-{theme}.gif')
