from PIL import Image, ImageDraw, ImageFont
import math
W,H=1600,1100
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
INK=(30,30,30); TAB=(70,110,200); P=(220,90,30); BAR=(140,140,140); GL=(150,200,220); GREY=(110,110,110)
d.text((30,20),"Oven holder v2: tablet sits high, leans back onto the oven front",font=FB(30),fill=INK)
d.text((30,62),"From your sketch: bar about 2/3 down the tablet, top resting against the oven. Holder = one short clip + ledge.",font=F(19),fill=INK)
# ----- side section
k=3.2; d.text((40,110),"A  Side section (1:1.4)",font=FB(22),fill=INK)
gx=600; d.rectangle([gx,140,gx+14,900],fill=GL); d.text((gx+20,150),"oven front\n(door glass /\npanel)",font=F(15),fill=INK)
bcx=gx-29*k-7.5*k; bcy=560; r=7.5*k
d.rectangle([bcx,bcy-5*k,gx,bcy+5*k],fill=(170,170,170),outline=INK)  # standoff
d.text((bcx+30,bcy+20),"handle standoff",font=F(13),fill=GREY)
# tablet: back touches bar front at ~64% down; top touches glass
Lt=157; T=9
# solve angle: top back point at glass x. back line passes tangent at bar front.
# param: angle a from vertical (top leaning toward oven). back-contact point on tablet at 0.64*Lt from top
best=None
for ai in range(5,60):
    a=math.radians(ai)
    cxp,cyp=bcx-r*math.cos(a),bcy-r*math.sin(a)   # tangent point on bar (normal pointing away up-left)
    up=(math.sin(a),-math.cos(a))
    top=(cxp+up[0]*0.64*Lt*k, cyp+up[1]*0.64*Lt*k)
    if top[0]>=gx-2: best=(ai,cxp,cyp,up); break
ai,cxp,cyp,up=best; a=math.radians(ai)
n=(-math.cos(a),-math.sin(a))  # toward screen side
topb=(cxp+up[0]*0.64*Lt*k,cyp+up[1]*0.64*Lt*k); botb=(cxp-up[0]*0.36*Lt*k,cyp-up[1]*0.36*Lt*k)
poly=[topb,botb,(botb[0]+n[0]*T*k,botb[1]+n[1]*T*k),(topb[0]+n[0]*T*k,topb[1]+n[1]*T*k)]
# holder: C clip around bar + strut down along tablet back + ledge
t=3*k
d.pieslice([bcx-r-t,bcy-r-t,bcx+r+t,bcy+r+t],100,420,fill=P,outline=INK)
strut_end=(botb[0]+up[0]*2,botb[1]+up[1]*2)
d.line([(cxp,cyp),strut_end],fill=P,width=int(t))
lb=(botb[0]-up[0]*t*0.5,botb[1]-up[1]*t*0.5)
lip=(lb[0]+n[0]*(T+5)*k,lb[1]+n[1]*(T+5)*k)
d.line([lb,lip],fill=P,width=int(t))
lip2=(lip[0]+up[0]*6*k,lip[1]+up[1]*6*k); d.line([lip,lip2],fill=P,width=int(t))
d.ellipse([bcx-r,bcy-r,bcx+r,bcy+r],fill=BAR,outline=INK)
d.polygon(poly,fill=TAB,outline=INK)
d.text((topb[0]-260,topb[1]-10),"top of tablet leans\non the oven front",font=F(15),fill=INK)
d.text((bcx-r-t-250,bcy-30),"C-clip on the bar,\ntablet back rests on it",font=F(15),fill=INK)
d.text((lip[0]-180,lip[1]+10),"ledge + lip under the\nbottom edge (~55 mm\nbelow the bar)",font=F(15),fill=INK)
d.text((40,930),f"Tilt ≈ {ai}° back: screen faces up toward you standing at the counter.\nAbout 2/3 of the tablet is above the bar, like your sketch.",font=F(17),fill=INK)
# ----- front view
fx=780; d.text((fx,110),"B  Front view",font=FB(22),fill=INK)
s=2.2; ox,oy=fx+20,160
d.rectangle([ox,oy,ox+760,oy+560],fill=(25,25,30)); d.text((ox+10,oy+8),"oven",font=F(15),fill=(200,200,200))
by=oy+330; cx=ox+380
d.rounded_rectangle([ox-10,by-7.5*s,ox+770,by+7.5*s],radius=14,fill=BAR,outline=INK)
tw,th=238*s,157*s*math.cos(a); ty1=by+0.36*157*s*math.cos(a); ty0=ty1-th
d.rounded_rectangle([cx-tw/2,ty0,cx+tw/2,ty1],radius=16,fill=(45,70,140),outline=(120,170,255),width=3)
d.text((cx-tw/2+12,ty0+10),"tablet (seen foreshortened, tilted back)",font=F(14),fill=(200,215,255))
for dx in (-75,75):
    x=cx+dx*s
    d.rectangle([x-9*s,by-9*s,x+9*s,ty1+4*s],outline=P,width=4)
    d.rectangle([x-12*s,ty1,x+12*s,ty1+5*s],fill=P,outline=INK)
d.text((cx-200,ty1+16),"two short clips with ledges, ~15 cm apart\n(maybe joined by a rail behind the tablet)",font=F(15),fill=(230,230,230))
d.text((fx,750),"Using it: bottom edge into the ledges, tip the top back\nuntil it rests on the oven. Lift out to take it.\nThe kickstand bump sits above/between the clips.\n\nOpen points\n• Where exactly the top touches: control panel or door glass?\n• Tablet + case thickness; kickstand disc position.\n• Rule stays: tablet off before the oven is on or the door opens\n  (the top rests on the oven front).",font=F(16),fill=INK)
im.save('/tmp/tabcase/cradle2.png')
print(ai)
