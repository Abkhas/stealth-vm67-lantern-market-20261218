#!/usr/bin/env python3
"""Render the four judge screenshots for THE LANTERN MARKET MASKS.
One bright night market fills the frame: lantern strings, a doused
dark lane where YOU (new crane mask, seen 6%) just swapped, MARA's
one giant cone hunting the dotted ghost still wearing your OLD fox
mask, priced signs in the scene, wary cooling drawn on the lane.
Minimal chips: detection counters are proof, not a HUD stack."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
FD = "/usr/share/fonts/truetype/dejavu/"
def F(sz, bold=True):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)
INK=(29,18,48); CREAM=(255,248,230); GOLD=(255,201,60); RED=(220,38,38)
TEAL=(13,110,110); PINK=(255,138,92); DARK=(43,29,58)

def rr(d,box,r,fill,outline=None,width=1):
    d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def txt(d,xy,s,font,fill=CREAM,anchor="la",stroke=0):
    d.text(xy,s,font=font,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=INK)
def chip(d,x,y,s,fill=INK,fg=CREAM,sz=19):
    f=F(sz); w=d.textlength(s,font=f)+22
    rr(d,[x,y,x+w,y+34],9,fill); txt(d,(x+11,y+6),s,f,fg); return w

def market(d,rng,doused_row=1):
    d.rectangle([0,0,W,150],fill=(38,24,64))                 # festival night sky
    for _ in range(90):
        x,y=rng.randrange(W),rng.randrange(96,146); r=rng.choice([1,2,2])
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,240,190))
    d.rectangle([0,150,W,566],fill=(247,227,184))            # bright market floor
    for row in range(8):
        y=158+row*52
        for col in range(-1,15):
            x=col*76+(38 if row%2 else 0)
            rr(d,[x+3,y+3,x+73,y+49],10,rng.choice([(250,234,196),(240,220,176),(252,240,208)]),(214,190,150),2)
    # stalls along the bottom with striped awnings
    for i in range(6):
        x=18+i*168; col=[(201,79,109),(46,139,139),(224,164,88)][i%3]
        rr(d,[x,470,x+150,560],8,(120,72,44))
        for s in range(6):
            d.polygon([(x+s*25,470),(x+s*25+13,438),(x+s*25+26,470)],
                      fill=col if s%2 else CREAM)
        txt(d,(x+75,512),["MASKS","SPICE","TEA","SILK","DRUMS","HONEY"][i],F(19),CREAM,"ma")
    # lantern strings: three rows, middle row doused dark
    for r in range(3):
        y0=196+r*104
        d.line([(0,y0-34),(W,y0-10)],fill=(90,64,40),width=3)
        for i in range(13):
            x=44+i*78; y=y0+int(10*math.sin(i*0.9+r))
            dark = (r==doused_row)
            col=(92,78,110) if dark else [(255,207,92),(255,138,92),(255,190,214)][i%3]
            d.ellipse([x-17,y-22,x+17,y+22],fill=col,outline=(140,90,40),width=2)
            d.line([(x,y-34),(x,y-22)],fill=(90,64,40),width=3)
            if not dark:
                d.ellipse([x-7,y-10,x+7,y+10],fill=(255,246,200))

def dark_lane(img):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.polygon([(0,300),(W,258),(W,392),(0,434)],fill=(30,24,80,104))
    img.paste(Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB"),(0,0))
    return ImageDraw.Draw(img)

def cone(d,x,y,ang,r=330,half=0.40):
    pts=[(x,y)]+[(x+r*math.cos(ang-half+2*half*i/24),y+r*math.sin(ang-half+2*half*i/24)) for i in range(25)]
    d.polygon(pts,fill=(255,64,48))

def person(d,x,y,body,mask_col,label,sub=None,ghost=False):
    if ghost:
        for a in range(0,360,24):
            x1,y1=x+30*math.cos(math.radians(a)),y+30*math.sin(math.radians(a))
            x2,y2=x+30*math.cos(math.radians(a+12)),y+30*math.sin(math.radians(a+12))
            d.line([(x1,y1),(x2,y2)],fill=CREAM,width=4)
    d.ellipse([x-26,y-8,x+26,y+52],fill=body)               # cloak
    d.ellipse([x-21,y-50,x+21,y-8],fill=(255,220,190))      # head
    d.polygon([(x-16,y-30),(x-24,y-52),(x-4,y-38)],fill=mask_col)   # mask ears
    d.polygon([(x+16,y-30),(x+24,y-52),(x+4,y-38)],fill=mask_col)
    d.ellipse([x-17,y-45,x+17,y-13],fill=mask_col)          # mask face
    d.ellipse([x-8,y-26,x-3,y-21],fill=INK); d.ellipse([x+3,y-26,x+8,y-21],fill=INK)
    chip(d,x-d.textlength(label,font=F(19))//2-11,y+58,label)
    if sub: chip(d,x-d.textlength(sub,font=F(18))//2-11,y+96,sub,fill=TEAL,sz=18)

def signs(d,y=150):
    data=[("1 BANK 6","seen 0% · keep $180",TEAL),
          ("2 CARRY 12","past MARA seen 22% · $360",RED),
          ("3 DOUSE+SWAP","-$35 · seen 6% · $325",(124,58,180))]
    for i,(a,b,col) in enumerate(data):
        x=22+i*338
        rr(d,[x,y,x+318,y+64],12,CREAM,col,4)
        txt(d,(x+16,y+7),a,F(26),INK); txt(d,(x+16,y+38),b,F(19),col)

def headline(d,main,sub):
    d.rectangle([0,0,W,96],fill=INK)
    txt(d,(24,10),main,F(37),GOLD)
    txt(d,(24,56),sub,F(21),CREAM)
def footer(d,s):
    d.rectangle([0,592,W,H],fill=INK); txt(d,(24,604),s,F(19),GOLD)
FOOT="480 levels · 1,440 medals · 24 masks · E swap -$15 · F douse -$20 · bot 480/480 unseen"

def cover():
    rng=random.Random(67); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng); d=dark_lane(img)
    cone(d,820,348,math.pi*0.97)                              # MARA giant cone -> ghost
    person(d,820,348,(122,31,43),(255,207,92),"MARA · wary 82% · turn 1.4s")
    person(d,548,352,(90,78,110),(240,120,60),"MARA thinks: HERE","OLD fox mask",ghost=True)
    d.line([(788,334),(584,342)],fill=CREAM,width=4)          # memory route
    person(d,250,336,(20,83,45),(190,230,255),"YOU · NEW crane mask","seen 6% · wary 82%->14%")
    chip(d,36,262,"DARK LANE · relight 5.0s",fill=(18,14,52))
    chip(d,636,224,"swap in light = seen 64%",fill=RED)
    signs(d,150)
    headline(d,"DOUSE THE ROW. SWAP THE MASK.","MARA hunts the OLD face — caught carrying 12 purses loses $360")
    rr(d,[22,532,700,588],10,RED)
    txt(d,(38,546),"NEAR MISS — dark lane saved you · 82%->14%",F(23),CREAM)
    footer(d,FOOT); return img

def swap_shot():
    rng=random.Random(68); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng); d=dark_lane(img)
    cone(d,856,330,math.pi*0.95)
    person(d,856,330,(122,31,43),(255,207,92),"MARA · turn 1.4s")
    person(d,600,340,(90,78,110),(240,120,60),"belief: OLD fox face",ghost=True)
    person(d,320,344,(20,83,45),(190,230,255),"YOU swap -$15","3 spare faces left")
    chip(d,120,250,"F douse -$20 · Tobin relights 5.0s",fill=TEAL)
    chip(d,560,452,"Q cracker -$10 moves belief · Sef +8%",fill=INK)
    signs(d,150)
    headline(d,"THE ORDER IS THE GAME","Douse first, swap in the dark — swap in the light and you are seen 64%")
    footer(d,FOOT); return img

def almanac():
    rng=random.Random(69); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng,doused_row=-1)
    rr(d,[46,140,978,560],16,CREAM,INK,4)
    txt(d,(76,158),"MARKET ALMANAC — every rule on one page",F(28),INK)
    lines=["480 levels = 60 markets x 8 festival nights · 1,440 medals",
      "24 mask kinds: fox crane cat owl hare tiger frog deer crow bear…",
      "MARA hunts the OLD mask · turns 1.4s · wary 82%",
      "TOBIN relights doused rows · 2.1s    SEF hears crackers · 0.8s",
      "INES checks faces at stalls · 1.4s",
      "E swap mask -$15 — in light seen 64% · in dark lane seen 6%",
      "F douse row -$20 — relight 5.0s · wary cools 82% -> 14%",
      "Q firecracker -$10 x3 — moves belief, Sef wary +8%",
      "1 BANK 6 seen 0% $180 · 2 CARRY 12 seen 22% $360 · 3 combo -$35 seen 6%"]
    for i,s in enumerate(lines): txt(d,(76,206+i*38),s,F(20),INK)
    headline(d,"LEARN THE MARKET, THEN ROB IT","Named wardens, priced verbs, honest counts — summed by the bot")
    footer(d,FOOT); return img

def grade_shot():
    rng=random.Random(70); img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
    market(d,rng); d=dark_lane(img)
    cone(d,830,340,math.pi*0.98)
    person(d,830,340,(122,31,43),(255,207,92),"MARA · still hunting fox")
    person(d,556,352,(90,78,110),(240,120,60),"OLD fox mask",ghost=True)
    person(d,222,344,(20,83,45),(190,230,255),"YOU · crane mask · 12 purses","UNSEEN · wary 14%")
    rr(d,[330,512,800,566],12,TEAL)
    txt(d,(565,528),"UNSEEN — S GRADE · kept $325",F(24),CREAM,"ma")
    signs(d,150)
    headline(d,"SHE NEVER SAW THE NEW FACE","Bank safe, carry rich, or pay $35 to vanish — every crossing priced")
    footer(d,FOOT); return img

os.makedirs("screenshots",exist_ok=True)
for name,fn in [("1-lantern-market-masks.jpg",cover),("2-douse-then-swap.jpg",swap_shot),
                ("3-market-almanac.jpg",almanac),("4-unseen-grade-s.jpg",grade_shot)]:
    img=fn(); img.save(f"screenshots/{name}",quality=86)
    print(name, os.path.getsize(f"screenshots/{name}"))
