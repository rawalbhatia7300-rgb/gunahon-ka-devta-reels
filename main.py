import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

BASE="/workspace/app"
OUT=os.path.join(BASE,"output")
os.makedirs(OUT,exist_ok=True)
os.makedirs(os.path.join(BASE,"assets","scenes"),exist_ok=True)
FONT=os.path.join(BASE,"assets","fonts","NotoSansDevanagari-Regular.ttf")
W,H=1080,1920

scenes=[
 ("एक ख़त", "Warm vintage paper background with title एक ख़त", (230,210,175)),
 ("पत्र", "A letter arrives", (220,200,165)),
 ("यात्रा", "Chander rushes", (210,190,155)),
 ("दहलीज़", "Doorway", (200,180,150)),
 ("मिलन", "Embrace", (190,170,145)),
 ("अंतिम क्षण", "Fading breath", (30,40,70)),
 ("गोद", "In arms", (20,30,60)),
 ("रात", "Night, moon, stars, final words", (15,25,55)),
]

for i,(title,desc,bg) in enumerate(scenes):
    img=Image.new("RGB",(W,H),bg)
    d=ImageDraw.Draw(img)
    # decorative border
    d.rectangle([40,40,W-40,H-40],outline=(120,80,60),width=4)
    # heading label
    font=ImageFont.truetype(FONT,60)
    d.rounded_rectangle([80,80,520,160],radius=20,fill=(245,235,215))
    d.text((100,95),title,font=font,fill=(90,40,30))
    # central circle illustration placeholder
    cx,cy=W//2,H//2
    d.ellipse([cx-260,cy-260,cx+260,cy+260],fill=(255,245,225),outline=(120,80,60),width=3)
    small=ImageFont.truetype(FONT,42)
    d.text((cx-200,cy-30),desc,font=small,fill=(60,40,30))
    img.save(os.path.join(BASE,"assets","scenes",f"scene_{i+1:02d}.png"))

# SRT
srt_lines=[
 (1,0.0,7.5,"एक ख़त"),
 (2,7.5,15.0,"गुनाहों के देवता में जब सुधा बीमार पड़ने लगती है,"),
 (3,15.0,22.5,"तो ससुराल से उसके पिता के नाम एक ख़त आता है।"),
 (4,22.5,30.0,"पिता के कहने पर चंदर भागा-भागा सुधा के ससुराल पहुंचा है।"),
 (5,30.0,37.5,"जैसे ही चंदर घर की दहलीज़ पर कदम रखता है, सुधा बिलख-बिलख कर रोने लगती है।"),
 (6,37.5,45.0,"चंदर आगे बढ़कर उसे अपने गले से लगा लेता है।"),
 (7,45.0,52.5,"उसी पल सुधा की साँसें धीमी पड़ने लगती हैं।"),
 (8,52.5,61.4,"तो समझो आज मैं अनंत काल के लिए तुमसे बिछड़ गई..."),
]
def ts(t):
    h=int(t//3600); m=int((t%3600)//60); s=int(t%60); ms=int((t-int(t))*1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
with open(os.path.join(OUT,"final_reel.srt"),"w",encoding="utf-8") as f:
    for i,s,e,txt in srt_lines:
        f.write(f"{i}\n{ts(s)} --> {ts(e)}\n{txt}\n\n")

print("assets+subs done")