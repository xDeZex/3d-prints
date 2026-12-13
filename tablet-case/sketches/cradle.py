from PIL import Image, ImageDraw, ImageFont
import math
W,H=1600,1200
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
INK=(30,30,30); TAB=(70,110,200); CASE=(200,215,230); P=(220,90,30); BAR=(140,140,140); GL=(150,200,220); GREY=(110,110,110); KS=(240,240,240)
d.text((30,20),"Oven holder: stays clipped on the handle, tablet (in its case) drops in",font=FB(30),fill=INK)
# ---------- A front view
d.text((40,80),"A  Front view, on the oven",font=FB(22),fill=INK)
s=2.0; ox,oy=60,150
# oven door
d.rectangle([ox,oy,ox+600,oy+520],fill=(25,25,30))
d.text((ox+10,oy+8),"oven door",font=F(15),fill=(200,200,200))
by=oy+120
d.rounded_rectangle([ox-10,by-7.5*s,ox+610,by+7.5*s],radius=14,fill=BAR,outline=INK)
cx=ox+300
# clips & legs (drawn first, tablet translucent overlay after)
for dx in (-70,70):
    x=cx+dx*s
    d.rectangle([x-8*s,by-10*s,x+8*s,by+10*s],fill=P,outline=INK)
    d.rectangle([x-6*s,by,x+6*s,by+112*s],fill=P,outline=INK)
d.rectangle([cx-70*s,by-10*s,cx+70*s,by-6*s],fill=P,outline=INK)
# tablet outline (landscape) seated on ledges
tw,th=238*s,157*s; ty1=by+110*s; ty0=ty1-th
d.rounded_rectangle([cx-tw/2,ty0,cx+tw/2,ty1],radius=16,outline=(120,170,255),width=4)
d.text((cx-tw/2+10,ty0+8),"tablet outline (in front)",font=F(15),fill=(150,190,255))
for dx in (-70,70):
    x=cx+dx*s
    d.rectangle([x-10*s,ty1,x+10*s,ty1+5*s],fill=P,outline=INK)
# kickstand zone
d.ellipse([cx-20*s-28*s,ty1-75*s,cx-20*s+28*s,ty1-19*s],outline=(255,255,255),width=2)
d.text((cx-90*s,ty1-16*s),"your kickstand sits here, between the legs",font=F(14),fill=(230,230,230))
d.text((cx+40*s,by-28*s),"rail",font=F(15),fill=INK)
d.text((ox,oy+540),"Two clips ~14 cm apart, joined by a thin rail over the bar.\nEach clip has a leg down to a small ledge under the tablet's\nbottom edge. Tablet top sits about where your photo had it.",font=F(16),fill=INK)
# ---------- B side section
bx0=760
d.text((bx0,80),"B  Side section through one clip (1:1.6)",font=FB(22),fill=INK)
k=3.0; gx=bx0+420; top=150
d.rectangle([gx,top,gx+12,top+620],fill=GL); d.text((gx+18,top),"door\nglass",font=F(15),fill=INK)
bcx=gx-29*k-7.5*k; bcy=top+170; r=7.5*k
# C clip ring around bar (opening at back-bottom)
t=3*k
d.pieslice([bcx-r-t,bcy-r-t,bcx+r+t,bcy+r+t],80,380,fill=P,outline=INK)
d.ellipse([bcx-r,bcy-r,bcx+r,bcy+r],fill=BAR,outline=INK)
# leg down at front of clip
lx=bcx-r-t
d.rectangle([lx-4,bcy,lx+t-4,bcy+110*k],fill=P,outline=INK)
# J ledge
ly=bcy+110*k
d.rectangle([lx-4-12*k,ly,lx+t-4,ly+3*k],fill=P,outline=INK)
d.rectangle([lx-4-12*k,ly-6*k,lx-4-9*k,ly+3*k],fill=P,outline=INK)
# tablet in case
tt=9*k; tx1=lx-4; tx0=tx1-tt
d.rectangle([tx0,ly-157*k*0.62,tx1,ly],fill=TAB,outline=INK)
d.text((tx0-120,ly-157*k*0.62+10),"tablet +\ncase ~9",font=F(15),fill=INK)
# kickstand bump below bar on back
d.rectangle([tx1+t-4,ly-60*k,tx1+t-4+5*k,ly-25*k],outline=GREY,width=2)
d.text((tx1+6*k+4,ly-50*k),"kickstand bump (grey):\nsits between the legs,\nnot in this cut; free\nspace behind it",font=F(14),fill=INK)
d.text((bcx+r+t+6,bcy-50),"C-clip snaps\non (Ø15 bar,\n~250° wrap)",font=F(14),fill=INK)
d.text((lx-12*k-90,ly+14),"J-ledge, 6 mm lip",font=F(14),fill=INK)
d.text((bx0,top+640),"The tablet leans back on the legs and rests\non the ledges: gravity holds it, no clamping.\nLeg length sets the hanging height.",font=F(16),fill=INK)
# ---------- C on/off
d.text((40,760),"C  Using it",font=FB(22),fill=INK)
steps=["1  Holder lives on the\n   handle all the time.\n   Snap off for cleaning.","2  Tablet: bottom edge into\n   the ledges, tip back\n   against the legs.","3  Take it: lift straight\n   up and out. Kickstand\n   and case untouched."]
for i,t in enumerate(steps): d.text((40+i*230,800),t,font=F(16),fill=INK)
d.text((40,900),"Open points\n• Measure: tablet+case thickness; kickstand disc position (from bottom\n  and left edge, landscape) so the legs clear it.\n• Ledge leaves the screen's bottom bezel free; no corner covered.\n• Door rule stays: tablet off before opening/using the oven.\n• PETG or ASA. ~2 parts' worth, maybe 15-20 g, one print.",font=F(16),fill=INK)
im.save('/tmp/tabcase/cradle.png')
