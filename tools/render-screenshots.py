#!/usr/bin/env python3
"""Judge screenshots for THE LANTERN MARKET MASKS — sheet rebuild r2.

Scene-first: every shot is ONE full-bleed market board. No rule cards,
no almanac, no plates. Priced options are ONE row of hanging signs
painted in the scene. Figures are 2x the r1 size, MARA's cone is
giant, her belief ghost wears a huge OLD fox face, and every label is
the same size as every number (28px) so the sheet reads at the
384x320 judge shrink. Mechanic/counts unchanged: 480 levels,
1,440 medals, bot 480/480 unseen.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
FD = "/usr/share/fonts/truetype/dejavu/"
def F(sz, bold=True):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)
INK=(29,18,48); CREAM=(255,248,230); GOLD=(255,201,60); RED=(220,38,38)
TEAL=(10,105,105); DARK=(43,29,58); WOOD=(110,64,34)
LBL=28  # label size == number size, everywhere in-scene

def rr(d,box,r,fill,outline=None,width=1):
    d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def txt(d,xy,s,font,fill=CREAM,anchor="la",stroke=0):
    d.text(xy,s,font=font,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=INK)

def headline(d, s):
    d.rectangle([0,0,W,62],fill=INK)
    sz=36
    while d.textlength(s,font=F(sz))>1000 and sz>24: sz-=2
    txt(d,(512,31),s,F(sz),GOLD,"ma")
def footer(d):
    d.rectangle([0,600,W,H],fill=INK)
    txt(d,(512,620),"480 levels · 1,440 medals · 24 masks · bot 480/480 unseen",
        F(24),GOLD,"ma")

def market(d, rng, doused=True):
    d.rectangle([0,62,W,600],fill=(247,227,184))            # bright floor, full bleed
    for row in range(9):
        y=70+row*60
        for col in range(-1,14):
            x=col*84+(42 if row%2 else 0)
            rr(d,[x+3,y+3,x+81,y+57],10,
               rng.choice([(250,234,196),(240,220,176),(252,240,208)]),(216,192,152),2)
    # stalls as cover blocks, left + right edges, striped awnings
    for i,(x,label) in enumerate([(8,"MASKS"),(866,"SILK")]):
        y=430
        col=[(201,79,109),(224,164,88)][i]
        rr(d,[x,y,x+150,y+92],8,(120,72,44))
        for s in range(6):
            d.polygon([(x+s*25,y),(x+s*25+13,y-30),(x+s*25+26,y)],
                      fill=col if s%2 else CREAM)
        txt(d,(x+75,y+30),label,F(LBL),CREAM,"ma")
    # lantern strings across the top of the scene; middle row doused
    for r in range(2):
        y0=196+r*92
        d.line([(0,y0-40),(W,y0-16)],fill=(90,64,40),width=4)
        for i in range(12):
            x=52+i*84; y=y0+int(9*math.sin(i*0.9+r))
            dark = doused and r==1
            col=(86,72,104) if dark else [(255,207,92),(255,138,92),(255,190,214)][i%3]
            d.ellipse([x-24,y-30,x+24,y+30],fill=col,outline=(140,90,40),width=3)
            d.line([(x,y-42),(x,y-30)],fill=(90,64,40),width=4)
            if not dark:
                d.ellipse([x-10,y-14,x+10,y+14],fill=(255,246,200))

def dark_lane(img, label=True):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.polygon([(0,330),(W,282),(W,452),(0,500)],fill=(26,20,74,118))
    img.paste(Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB"),(0,0))
    d=ImageDraw.Draw(img)
    if label:
        txt(d,(12,336),"DARK LANE 5.0s",F(LBL),CREAM,"la",stroke=2)
    return d

def price_row(d):
    """ONE row of priced signs hanging in the scene. Nothing else."""
    data=[("1 BANK 6","seen 0% $180",TEAL),
          ("2 CARRY 12","seen 22% $360",RED),
          ("3 DOUSE+SWAP","-$35 6% $325",(124,58,180))]
    for i,(a,b,col) in enumerate(data):
        x=26+i*332
        d.line([(x+40,62),(x+40,78)],fill=WOOD,width=5)
        d.line([(x+276,62),(x+276,78)],fill=WOOD,width=5)
        rr(d,[x,78,x+316,152],10,(255,244,214),col,5)
        txt(d,(x+158,84),a,F(LBL),INK,"ma")
        txt(d,(x+158,116),b,F(LBL),col,"ma")

def cone(img, x, y, ang, r=560, half=0.34):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    pts=[(x,y)]+[(x+r*math.cos(ang-half+2*half*i/28),
                  y+r*math.sin(ang-half+2*half*i/28)) for i in range(29)]
    od.polygon(pts,fill=(255,52,36,150))
    od.line(pts[1:],fill=(255,52,36,235),width=5)
    img.paste(Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB"),(0,0))
    return ImageDraw.Draw(img)

def person(d, x, y, body, mask_col, label, sub=None, ghost=False, fox=False, dy=112):
    """2x figure: ~190px tall, huge readable mask face."""
    if ghost:
        for a in range(0,360,16):
            x1,y1=x+74*math.cos(math.radians(a)),y-40+74*math.sin(math.radians(a))
            x2,y2=x+74*math.cos(math.radians(a+8)),y-40+74*math.sin(math.radians(a+8))
            d.line([(x1,y1),(x2,y2)],fill=CREAM,width=6)
    d.ellipse([x-52,y-6,x+52,y+104],fill=body)              # cloak
    d.polygon([(x-52,y+104),(x+52,y+104),(x+34,y+18),(x-34,y+18)],fill=body)
    d.ellipse([x-42,y-100,x+42,y-16],fill=(255,220,190))   # head
    if fox:  # pointed fox ears, orange
        d.polygon([(x-38,y-62),(x-52,y-112),(x-8,y-80)],fill=mask_col)
        d.polygon([(x+38,y-62),(x+52,y-112),(x+8,y-80)],fill=mask_col)
    else:    # crane crest
        d.polygon([(x-6,y-96),(x+2,y-128),(x+14,y-94)],fill=mask_col)
    d.ellipse([x-38,y-92,x+38,y-22],fill=mask_col)          # mask face
    d.ellipse([x-18,y-60,x-6,y-46],fill=INK)
    d.ellipse([x+6,y-60,x+18,y-46],fill=INK)
    d.polygon([(x-8,y-38),(x+8,y-38),(x,y-26)],fill=INK)    # snout/beak
    # label painted under the figure, label size == number size
    for i,s in enumerate([label]+([sub] if sub else [])):
        yy=y+dy+i*36
        w=d.textlength(s,font=F(LBL))+24
        rr(d,[x-w/2,yy,x+w/2,yy+36],9,INK)
        txt(d,(x,yy+3),s,F(LBL),CREAM,"ma")

def exit_gate(d, x=928):
    d.rectangle([x-58,300,x+58,600],fill=(70,44,96))
    d.polygon([(x-72,300),(x,238),(x+72,300)],fill=RED)
    rr(d,[x-50,330,x+50,600],26,(255,240,190),GOLD,5)
    txt(d,(x,352),"EXIT",F(34),INK,"ma")
    txt(d,(x,396),"$325",F(LBL),TEAL,"ma")

def cover():
    rng=random.Random(67); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng); d=dark_lane(img)
    exit_gate(d)
    d=cone(img,806,320,math.pi*0.99)                        # giant cone -> ghost
    d.line([(752,340),(612,344)],fill=CREAM,width=6)        # memory route
    person(d,806,360,(122,31,43),(255,207,92),"MARA 82%",dy=148)
    person(d,540,364,(90,78,110),(240,120,60),
           "BELIEVES: HERE","OLD FOX FACE",ghost=True,fox=True,dy=112)
    person(d,208,368,(18,92,50),(190,230,255),
           "YOU NEW FACE","seen 6%",dy=148)
    price_row(d)
    headline(d,"CARRY 12 PAST MARA: $360 — CAUGHT, LOSE ALL")
    footer(d); return img

def swap_shot():
    """Shot 2: one big readable board, the order-of-verbs moment."""
    rng=random.Random(68); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng); d=dark_lane(img)
    exit_gate(d)
    d=cone(img,806,320,math.pi*0.99)
    person(d,806,360,(122,31,43),(255,207,92),"MARA 82%",dy=148)
    person(d,560,364,(90,78,110),(240,120,60),
           "BELIEVES: HERE","OLD FOX FACE",ghost=True,fox=True,dy=112)
    person(d,208,368,(18,92,50),(190,230,255),
           "YOU swap -$15","seen 6%",dy=148)
    # Tobin leaving his post to relight, doused row above him
    person(d,400,428,(70,60,140),(255,190,214),"TOBIN",dy=112)
    txt(d,(208,282),"F douse -$20",F(LBL),CREAM,"ma",stroke=2)
    price_row(d)
    headline(d,"DOUSE -$20 THEN SWAP -$15: LIT = SEEN 64%")
    footer(d); return img

def wardens_shot():
    """Shot 3 (was almanac): full scene, other wardens + cracker."""
    rng=random.Random(69); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng); d=dark_lane(img)
    exit_gate(d)
    d=cone(img,792,320,math.pi*0.97)
    person(d,792,360,(122,31,43),(255,207,92),"MARA 1.4s",dy=148)
    person(d,540,364,(90,78,110),(240,120,60),
           "BELIEF MOVED","OLD FOX FACE",ghost=True,fox=True,dy=112)
    person(d,196,368,(18,92,50),(190,230,255),
           "YOU -$10","SEF +8%",dy=148)
    # firecracker burst where belief was pulled to
    for a in range(0,360,30):
        d.line([(520+86*math.cos(math.radians(a)),300+40*math.sin(math.radians(a))),
                (520+118*math.cos(math.radians(a)),300+56*math.sin(math.radians(a)))],
               fill=GOLD,width=6)
    person(d,360,428,(40,110,110),(255,220,150),"SEF 0.8s",dy=112)
    price_row(d)
    headline(d,"CRACKER -$10 MOVES HER BELIEF — SEF +8%")
    footer(d); return img

def grade_shot():
    rng=random.Random(70); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng); d=dark_lane(img,label=False)
    exit_gate(d)
    d=cone(img,612,320,math.pi*1.0)
    person(d,612,360,(122,31,43),(255,207,92),"MARA 82%",dy=148)
    person(d,356,364,(90,78,110),(240,120,60),
           "OLD FOX FACE","never saw YOU",ghost=True,fox=True,dy=112)
    person(d,820,368,(18,92,50),(190,230,255),
           "YOU 12 purses","UNSEEN $325",dy=148)
    price_row(d)
    headline(d,"UNSEEN AT THE GATE: KEPT $325, WARY 14%")
    footer(d); return img

os.makedirs("screenshots",exist_ok=True)
for name,fn in [("1-lantern-market-masks.jpg",cover),
                ("2-douse-then-swap.jpg",swap_shot),
                ("3-cracker-moves-belief.jpg",wardens_shot),
                ("4-unseen-grade-s.jpg",grade_shot)]:
    img=fn(); img.save(f"screenshots/{name}",quality=86)
    print(name, os.path.getsize(f"screenshots/{name}"))
old="screenshots/3-market-almanac.jpg"
if os.path.exists(old):
    os.remove(old); print("removed", old)
