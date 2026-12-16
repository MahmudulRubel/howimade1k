#!/usr/bin/env python3
"""Original featured images for HowIMade1K featured profiles.
Branded receipt-style design, product name + verified revenue only.
No logos, no fake screenshots."""
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "featured-images")
os.makedirs(OUT, exist_ok=True)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PALETTES = [  # (bg, accent, dark)
    ((251,248,241),(2,122,72),(16,24,40)),
    ((255,250,235),(180,83,9),(40,24,8)),
    ((239,248,255),(23,92,211),(12,30,60)),
    ((253,242,248),(190,24,93),(50,10,30)),
    ((240,253,244),(21,128,61),(10,40,25)),
    ((245,243,255),(109,40,217),(30,15,60)),
]
def rev_short(v):
    v=float(v)
    return f"${v/1000:.1f}K".replace(".0K","K") if v>=1000 else f"${v:,.0f}"
def fit(draw, text, font_path, max_w, start):
    size=start
    while size>20:
        f=ImageFont.truetype(font_path,size)
        if draw.textlength(text,font=f)<=max_w: return f
        size-=4
    return ImageFont.truetype(font_path,20)

curated=json.load(open(os.path.join(ROOT,"curated.json")))
for i,c in enumerate(curated):
    bg,acc,dark=PALETTES[i%len(PALETTES)]
    img=Image.new("RGB",(1200,630),bg); d=ImageDraw.Draw(img,"RGBA")
    # abstract rising bars + arrow, right side
    for j,h in enumerate([90,150,230,330,450]):
        x=860+j*62
        d.rounded_rectangle([x,560-h,x+42,560],12,fill=acc+(70+j*35,))
    d.line([(850,470),(940,390),(1010,320),(1130,170)],fill=acc,width=14,joint="curve")
    d.polygon([(1130,140),(1100,205),(1165,200)],fill=acc)
    for gx in range(60,1200,60):
        for gy in range(50,630,60):
            d.ellipse([gx,gy,gx+4,gy+4],fill=dark+(28,))
    # receipt card
    d.rounded_rectangle([56,52,830,578],28,fill=(255,255,255),outline=dark+(40,),width=2)
    d.rounded_rectangle([92,88,300,132],22,fill=acc)
    d.text((116,97),"FEATURED",font=ImageFont.truetype(SANSB,24),fill=(255,255,255))
    d.text((322,97),c["category"].upper(),font=ImageFont.truetype(SANSB,22),fill=dark+(170,))
    title=f"How I made {rev_short(c['revenue_value'])} with"
    d.text((92,160),title,font=fit(d,title,SERIF,690,54),fill=dark)
    d.text((92,228),c["product"],font=fit(d,c["product"],SERIF,690,76),fill=acc)
    y=330
    for line in textwrap.wrap(c["tagline"],width=52)[:3]:
        d.text((92,y),line,font=ImageFont.truetype(SANS,27),fill=dark+(205,)); y+=38
    d.line([(92,478),(790,478)],fill=dark+(45,),width=2)
    d.text((92,498),c["revenue_display"],font=fit(d,c["revenue_display"],SANSB,470,40),fill=dark)
    d.text((92,548),"howimade1k.online",font=ImageFont.truetype(SANSB,24),fill=acc)
    img.save(os.path.join(OUT,c["slug"]+".webp"),quality=72,method=6)
    print(c["slug"], os.path.getsize(os.path.join(OUT,c["slug"]+".webp")))

# Demo story images (labelled DEMO in design)
DEMOS=[("demo-invoiceping","InvoicePing","$4.2K","Micro SaaS","Automatic invoice reminders for freelancers who hate chasing payments."),
("demo-promptshelf","PromptShelf","$12.4K","AI Tools","A shared prompt library for small marketing teams."),
("demo-freelancer-hq","Freelancer HQ Template","$2.8K","Digital Products","A Notion operating system for solo freelancers."),
("demo-tabtamer","TabTamer","$6.7K","Apps & Extensions","A browser extension that tames tab chaos for researchers."),
("demo-bakery-guide","City Bakery Guide","$3.1K","Content Sites","A local guide site listing independent bakeries."),
("demo-logo-sprint","Logo Sprint Studio","$9.3K","Productized Services","Fixed-price logo sprints for new businesses.")]
for i,(slug,product,rev,cat,tag) in enumerate(DEMOS):
    bg,acc,dark=PALETTES[i%len(PALETTES)]
    img=Image.new("RGB",(1200,630),bg); d=ImageDraw.Draw(img,"RGBA")
    for j,h in enumerate([90,150,230,330,450]):
        x=860+j*62; d.rounded_rectangle([x,560-h,x+42,560],12,fill=acc+(70+j*35,))
    d.line([(850,470),(940,390),(1010,320),(1130,170)],fill=acc,width=14,joint="curve")
    d.polygon([(1130,140),(1100,205),(1165,200)],fill=acc)
    d.rounded_rectangle([56,52,830,578],28,fill=(255,255,255),outline=dark+(40,),width=2)
    d.rounded_rectangle([92,88,240,132],22,fill=(180,83,9))
    d.text((116,97),"DEMO",font=ImageFont.truetype(SANSB,24),fill=(255,255,255))
    d.text((262,97),cat.upper(),font=ImageFont.truetype(SANSB,22),fill=dark+(170,))
    d.text((92,160),f"How I made {rev} with",font=fit(d,f"How I made {rev} with",SERIF,690,54),fill=dark)
    d.text((92,228),product,font=fit(d,product,SERIF,690,76),fill=acc)
    y=330
    for line in textwrap.wrap(tag,width=52)[:3]:
        d.text((92,y),line,font=ImageFont.truetype(SANS,27),fill=dark+(205,)); y+=38
    d.line([(92,478),(790,478)],fill=dark+(45,),width=2)
    d.text((92,498),"Demo example — not real revenue",font=ImageFont.truetype(SANSB,34),fill=dark)
    d.text((92,548),"howimade1k.online",font=ImageFont.truetype(SANSB,24),fill=acc)
    img.save(os.path.join(OUT,slug+".webp"),quality=72,method=6)
    print(slug)
