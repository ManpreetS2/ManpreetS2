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
    w,h=(600,724) if mobile else (1200,675)
    src=Image.open(OUT/'hero-schematic-source.webp').convert('RGB')
    if mobile:
        im=Image.new('RGB',(w,h),(11,16,16)); im.paste(src.resize((780,439),Image.Resampling.LANCZOS),(-175,285))
    else: im=src.copy()
    if theme=='light':
        veil=Image.new('RGB',im.size,(237,235,229)); mask=Image.new('L',im.size); m=ImageDraw.Draw(mask)
        for x in range(w):
            strength = .94 if mobile else max(.04, min(.94, (w*.58-x)/(w*.22)))
            if mobile and x >= 0: strength = .10
            m.line((x,0,x,h),fill=int(255*strength))
        if mobile: m.rectangle((0,0,w,285),fill=240)
        im=Image.composite(veil,im,mask)
    overlay=Image.new('RGBA',im.size); od=ImageDraw.Draw(overlay)
    # A signal travels from the operator toward the machinery.
    u=frame/23; x,y=((238+210*u,544-64*u) if mobile else (630+510*u,400-70*u))
    od.line((x-22,y+4,x+10,y-2),fill=(174,232,192,200),width=4); od.ellipse((x-8,y-8,x+8,y+8),fill=(214,255,226,230)); overlay=overlay.filter(ImageFilter.GaussianBlur(4)); im=Image.alpha_composite(im.convert('RGBA'),overlay)
    d=ImageDraw.Draw(im); ink='#f5f3ed' if theme=='dark' else '#222629'; muted='#b7b9b6' if theme=='dark' else '#535b5c'
    text(d,(44,40),'LIVING ENGINEERING ARCHIVE',17,muted,True)
    text(d,(42,88),'Manpreet',65 if mobile else 72,ink,True)
    text(d,(42,160),'Singh',65 if mobile else 72,ink,True)
    text(d,(46,238),'SOFTWARE SYSTEMS  /  AI  /  RESEARCH',16,muted)
    return im.convert('RGB')
PROJECTS=[('01','CareerPilot','Human-reviewed application research'),('02','EquityTrace','Transparent financial research'),('03','R.E.A.C.T.','Exploratory controller research'),('04','StrikeCaller','Spoken martial arts training'),('05','System Down Simulator','Practice incident response'),('06','PagePulse','Evidence-backed webpage monitoring'),('07','IntegrationLab','OAuth, webhook and API diagnostics')]
def card(i,theme,frame=0):
    num,title,desc=PROJECTS[i]; w,h=800,610; bg='#15191b' if theme=='dark' else '#eeeae3'; ink='#f2f1ec' if theme=='dark' else '#202628'; muted='#aab1af' if theme=='dark' else '#596261'
    im=Image.new('RGB',(w,h),bg); art=Image.open(next((ROOT/'assets/illustrations').glob(num+'-*'))).convert('RGB').resize((760,428),Image.Resampling.LANCZOS); im.paste(art,(20,20)); d=ImageDraw.Draw(im)
    # Each accent expresses the project's action; all motion repeats continuously.
    t=frame/24; a=math.tau*t; accent='#9ed9b4'; warm='#e6a46d'
    if i == 0:  # document lines resolve in sequence
        for j in range(4):
            if (frame//4+j)%6<4: d.line((555,155+j*12,625-(j%2)*20,155+j*12),fill=warm,width=3)
    elif i == 1:  # measured data points join a financial series
        pts=[(510+j*25,300-int((.5+.5*math.sin(a-j*.6))*24)-j*10) for j in range(6)]
        d.line(pts,fill=accent,width=3)
        for x,y in pts:d.ellipse((x-3,y-3,x+3,y+3),fill=accent)
    elif i == 2:  # orbit and phase ring around the research instrument
        d.arc((270,140,530,320),0,360,fill='#648f79',width=2)
        for k in range(3):
            angle=a+k*math.tau/3;x=400+130*math.cos(angle);y=230+90*math.sin(angle)
            d.ellipse((x-5,y-5,x+5,y+5),fill=accent)
    elif i == 3:  # moving audio envelope for spoken combinations
        pts=[(85+j*5,345+int(math.sin(j*.36-a)*math.sin(j*math.pi/90)*23)) for j in range(91)]
        d.line(pts,fill=accent,width=3)
    elif i == 4:  # server indicators change state as an incident is diagnosed
        for j in range(5):
            col=warm if (frame//4+j)%7<2 else '#67b589';x=290+j*14
            d.rounded_rectangle((x,232,x+8,241),radius=2,fill=col)
    elif i == 5:  # change-detection corners advance between regions
        x=245+int(50*(.5+.5*math.sin(a)));y=165+int(18*math.cos(a))
        for dx,dy,sx,sy in [(0,0,1,1),(150,0,-1,1),(0,90,1,-1),(150,90,-1,-1)]:
            d.line((x+dx,y+dy,x+dx+sx*18,y+dy),fill=accent,width=3);d.line((x+dx,y+dy,x+dx,y+dy+sy*18),fill=accent,width=3)
    else:  # packets advance through separate integration channels
        for j in range(3):
            x=125+int(290*((t+j/3)%1));y=278-j*25
            d.rounded_rectangle((x-8,y-5,x+8,y+5),radius=3,fill=accent)
    text(d,(24,480),title,44,ink,True); text(d,(24,546),desc,26,muted)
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
    panel='#202928' if theme=='dark' else '#dedbd2'; rim='#52615c' if theme=='dark' else '#a2aba4'
    d.rounded_rectangle((8,12,w-9,h-12),radius=12,fill=panel,outline=rim,width=2)
    d.line((20,25,w-20,25),fill='#75877c' if theme=='dark' else '#f6f3ed',width=2)
    text(d,(30,39),'SIGNAL BUS  /  TEN MODULES',14,muted,True)
    for x in (20,w-20):
        for y in (25,h-25):d.ellipse((x-3,y-3,x+3,y+3),fill=rim)
    cols=2 if mobile else 5; rows=5 if mobile else 2
    for i,name in enumerate(TECH):
        col=i%cols; row=i//cols; x=30+col*((w-60)//cols); y=92+row*(60 if mobile else 65)
        right=x+min(180,(w-60)//cols-12)
        d.line((x,y+35,right,y+35),fill='#67564b',width=3)
        if i==int(frame*10/24):
            d.line((x,y+35,right,y+35),fill='#dba071',width=3);d.ellipse((right-4,y+31,right+4,y+39),fill='#ffe0b4')
        if col<cols-1:d.line((right,y+35,30+(col+1)*((w-60)//cols),y+35),fill='#67564b',width=2)
        im.paste(MARKS[(ICONS[i],theme)],(x,y-3),MARKS[(ICONS[i],theme)]);text(d,(x+36,y-2),name,23,ink,True)
    return im
for theme in ('dark','light'):
    for mobile in (False,True):
        key=('mobile' if mobile else 'desktop')+'-'+theme
        frames=[hero(theme,mobile,i) for i in range(24)]; save(frames[0],f'hero-{key}-static.webp'); gif(frames,f'hero-{key}.gif')
        frames=[stack(theme,mobile,i) for i in range(24)]; save(frames[0],f'stack-{key}-static.webp'); gif(frames,f'stack-{key}.gif')
    for i in range(7):
        im=card(i,theme); save(im,f'{PROJECTS[i][0]}-{theme}-static.webp')
        gif([card(i,theme,j) for j in range(24)],f'{PROJECTS[i][0]}-{theme}.gif')
