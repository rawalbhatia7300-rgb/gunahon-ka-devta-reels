import os, math
from PIL import Image, ImageDraw, ImageFilter

BASE="/workspace/app"
OUT=os.path.join(BASE,"output")
os.makedirs(OUT,exist_ok=True)
os.makedirs(os.path.join(BASE,"assets","scenes"),exist_ok=True)
FONT=os.path.join(BASE,"assets","fonts","NotoSansDevanagari-Regular.ttf")
from PIL import ImageFont
W,H=1080,1920

def gradient(img,top,bot):
    d=ImageDraw.Draw(img)
    for y in range(H):
        t=y/H
        c=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3))
        d.line([(0,y),(W,y)],fill=c)

def stars(d,n=80):
    import random
    random.seed(1)
    for _ in range(n):
        x=random.randint(0,W); y=random.randint(0,H//2)
        r=random.choice([1,1,2])
        d.ellipse([x-r,y-r,x+r,y+r],fill=(230,230,255))

scenes=[
 (1,(230,205,170),(180,150,110),"day"),
 (2,(225,200,160),(175,145,105),"day"),
 (3,(220,195,155),(170,140,100),"day"),
 (4,(215,190,150),(165,135,95),"day"),
 (5,(210,185,145),(160,130,90),"day"),
 (6,(20,30,65),(8,12,30),"night"),
 (7,(15,25,55),(5,10,25),"night"),
 (8,(10,20,50),(3,8,20),"night"),
]
titles=["एक ख़त","पत्र","यात्रा","दहलीज़","मिलन","अंतिम क्षण","गोद","रात"]
for i,(idx,top,bot,mode) in enumerate(scenes):
    img=Image.new("RGB",(W,H),top)
    gradient(img,top,bot)
    d=ImageDraw.Draw(img)
    if mode=="night":
        stars(d)
        # moon
        d.ellipse([W-260,120,W-120,260],fill=(245,245,220))
        d.ellipse([W-230,140,W-100,270],fill=(10,20,50))
    # paper texture overlay
    tex=Image.new("L",(W,H),0)
    td=ImageDraw.Draw(tex)
    import random
    random.seed(2)
    for _ in range(3000):
        x=random.randint(0,W-1); y=random.randint(0,H-1)
        td.point((x,y),fill=random.randint(0,40))
    tex=tex.filter(ImageFilter.GaussianBlur(1))
    img=img.convert("RGB")
    # blend texture lightly
    # border
    d=ImageDraw.Draw(img)
    d.rectangle([36,36,W-36,H-36],outline=(110,70,50),width=5)
    d.rectangle([44,44,W-44,H-44],outline=(160,120,90),width=2)
    # heading label
    label_font=ImageFont.truetype(FONT,56)
    tw,_=d.textlength(titles[i],font=label_font),0
    d.rounded_rectangle([70,70,70+int(tw)+60,150],radius=24,fill=(245,235,215),outline=(110,70,50),width=2)
    d.text((100,82),titles[i],font=label_font,fill=(90,40,30))
    # central illustration circle
    cx,cy=W//2,H//2-60
    d.ellipse([cx-300,cy-300,cx+300,cy+300],fill=(250,240,215),outline=(110,70,50),width=4)
    # simple character silhouettes
    if mode=="day":
        # two figures
        d.ellipse([cx-120,cy-180,cx-40,cy-100],fill=(90,60,40))  # head
        d.rectangle([cx-130,cy-100,cx-30,cy+120],fill=(120,80,50)) # body
        d.ellipse([cx+40,cy-180,cx+120,cy-100],fill=(90,60,40))
        d.rectangle([cx+30,cy-100,cx+130,cy+120],fill=(150,90,60))
    else:
        # lone figure
        d.ellipse([cx-60,cy-180,cx+60,cy-60],fill=(200,190,170))
        d.rectangle([cx-70,cy-60,cx+70,cy+160],fill=(60,50,70))
    # bottom subtitle panel placeholder
    d.rounded_rectangle([60,H-320,W-60,H-120],radius=28,fill=(245,238,220),outline=(110,70,50),width=2)
    img.save(os.path.join(BASE,"assets","scenes",f"scene_{i+1:02d}.png"))
print("done")