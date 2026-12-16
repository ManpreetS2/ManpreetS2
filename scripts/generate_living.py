#!/usr/bin/env python3
"""Generate the Living Engineering Archive display assets from archived sources."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, shutil, subprocess, tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/living'
OUT.mkdir(exist_ok=True)
FONT = os.environ.get('ARCHIVE_FONT', '/System/Library/Fonts/Supplemental/Arial.ttf')
BOLD = os.environ.get('ARCHIVE_FONT_BOLD', '/System/Library/Fonts/Supplemental/Arial Bold.ttf')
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
        veil=Image.new('RGB',im.size,(237,235,229)); mask=Image.new('L',im.size); m=ImageDraw.Draw(mask)
        for x in range(w):
            strength = .94 if mobile else max(.04, min(.94, (w*.58-x)/(w*.22)))
            if mobile and x >= 0: strength = .10
            m.line((x,0,x,h),fill=int(255*strength))
        if mobile: m.rectangle((0,0,w,295),fill=240)
        im=Image.composite(veil,im,mask)
    overlay=Image.new('RGBA',im.size); od=ImageDraw.Draw(overlay)
    # A moving refracted highlight is confined to the optical assembly.
    t=2*math.pi*frame/24; cx,cy=((285,425) if mobile else (685,210)); x=cx+45*math.cos(t); y=cy+35*math.sin(t)
    od.ellipse((x-26,y-26,x+26,y+26),fill=(255,180,80,150)); od.line((x-22,y+18,x+16,y-20),fill=(255,228,167,190),width=5); overlay=overlay.filter(ImageFilter.GaussianBlur(8)); im=Image.alpha_composite(im.convert('RGBA'),overlay)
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
    if i == 0:
        x=80+int(640*frame/23); d.line((x,32,x,432),fill='#eaa166',width=2)
    if i == 2:
        a=2*math.pi*frame/24; x=400+135*math.cos(a); y=230+90*math.sin(a)
        d.ellipse((x-7,y-7,x+7,y+7),fill='#eaa166'); d.arc((265,140,535,320),0,360,fill='#92715c',width=2)
    text(d,(24,466),'SELECTED SYSTEM',15,muted,True); text(d,(24,496),title,35,ink,True); text(d,(24,556),desc,21,muted)
    return im
TECH=['Python','TypeScript','React','FastAPI','Node.js','SQL','DuckDB','SQLite','Polars','Vite']
ICONS=['python','typescript','react','fastapi','nodedotjs',None,'duckdb','sqlite','polars','vite']
def icon(name,theme):
    color='#f2f1ec' if theme=='dark' else '#202628'
    if name is None:
        im=Image.new('RGBA',(28,28)); d=ImageDraw.Draw(im); d.ellipse((4,3,24,11),outline=color,width=2); d.line((4,7,4,22),fill=color,width=2); d.line((24,7,24,22),fill=color,width=2); d.arc((4,17,24,26),0,180,fill=color,width=2); return im
    svg=(ROOT/'assets/tech/icons'/f'{name}.svg').read_text().replace('<path ',f'<path fill="{color}" ')
    with tempfile.TemporaryDirectory() as tmp:
        source=Path(tmp)/'icon.svg'; target=Path(tmp)/'icon.png'; source.write_text(svg)
        subprocess.run(['magick','-background','none','-density','144',str(source),'-resize','28x28',str(target)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        return Image.open(target).convert('RGBA')
MARKS={(name,theme):icon(name,theme) for name in ICONS for theme in ('dark','light')}
def stack(theme,mobile,frame):
    w,h=(600,420) if mobile else (1200,250); bg='#15191b' if theme=='dark' else '#eeeae3'; ink='#eeeae3' if theme=='dark' else '#202628'; muted='#aab1af' if theme=='dark' else '#596261'
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
    cols=2 if mobile else 5; rows=5 if mobile else 2
    for i,name in enumerate(TECH):
        col=i%cols; row=i//cols; x=30+col*((w-60)//cols); y=92+row*(60 if mobile else 65)
        d.line((x,y+35,x+min(180,(w-60)//cols-12),y+35),fill='#665349',width=2)
        if i==int(frame*10/24): d.ellipse((x-4,y+31,x+4,y+39),fill='#e5a06c')
        im.paste(MARKS[(ICONS[i],theme)],(x,y-3),MARKS[(ICONS[i],theme)]);text(d,(x+36,y-2),name,23,ink,True)
    return im
for theme in ('dark','light'):
    for mobile in (False,True):
        key=('mobile' if mobile else 'desktop')+'-'+theme
        frames=[hero(theme,mobile,i) for i in range(24)]; save(frames[0],f'hero-{key}-static.webp'); gif(frames,f'hero-{key}.gif')
        frames=[stack(theme,mobile,i) for i in range(24)]; save(frames[0],f'stack-{key}-static.webp'); gif(frames,f'stack-{key}.gif')
    for i in range(7):
        im=card(i,theme); save(im,f'{PROJECTS[i][0]}-{theme}-static.webp')
        if i in (0,2): gif([card(i,theme,j) for j in range(24)],f'{PROJECTS[i][0]}-{theme}.gif')
