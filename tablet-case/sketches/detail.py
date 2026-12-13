from PIL import Image, ImageDraw, ImageFont
import math
W,H=1600,1200
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
INK=(30,30,30); CASE=(200,215,230); PLATE=(235,235,235); ARM=(220,90,30); DISC=(160,160,160); BAR=(120,120,120); GREY=(110,110,110)
d.text((30,20),"Details: reuse your current case + one clip-on plate. The hook is the folding arm.",font=FB(30),fill=INK)
# ---- A: back view, arm folded
d.text((40,80),"A  Back view, arm folded (everyday)",font=FB(22),fill=INK)
x0,y0,s=60,130,2.0  # mm->px
w,h=236*s,155*s
d.rounded_rectangle([x0,y0,x0+w,y0+h],radius=18,fill=CASE,outline=INK,width=2)
d.text((x0+8,y0+h+6),"your clear case (stays on)",font=F(15),fill=GREY)
m=6*s
d.rounded_rectangle([x0+m,y0+m,x0+w-m,y0+h-m],radius=14,fill=PLATE,outline=INK,width=2)
for cx,cy,sx,sy in [(x0,y0,1,1),(x0+w,y0,-1,1),(x0,y0+h,1,-1),(x0+w,y0+h,-1,-1)]:
    L=28*s
    d.line([(cx,cy+sy*L),(cx,cy),(cx+sx*L,cy)],fill=INK,width=9)
d.text((x0+w-150,y0-26),"corner hooks wrap the case",font=F(15),fill=INK)
# turntable disc centered, upper third
dc=(x0+w/2,y0+h*0.38); R=32*s
d.ellipse([dc[0]-R,dc[1]-R,dc[0]+R,dc[1]+R],fill=DISC,outline=INK,width=2)
# arm folded in pocket pointing down
aw=14*s; al=105*s
d.rounded_rectangle([dc[0]-aw/2-4,dc[1]-6,dc[0]+aw/2+4,dc[1]+al+6],radius=10,outline=GREY,width=2)
d.rounded_rectangle([dc[0]-aw/2,dc[1],dc[0]+aw/2,dc[1]+al],radius=12,fill=ARM,outline=INK)
d.ellipse([dc[0]-9,dc[1]-4,dc[0]+9,dc[1]+14],fill=INK)
# notch marking on arm
ny=dc[1]+42*s; d.line([(dc[0]-aw/2,ny),(dc[0]+aw/2,ny)],fill=INK,width=3)
d.text((dc[0]+aw/2+10,ny-10),"saddle notch (inside face)",font=F(15),fill=INK)
d.text((dc[0]+R+8,dc[1]-R),"turntable, clicks every 90°",font=F(15),fill=INK)
d.text((dc[0]+aw/2+10,dc[1]+al-20),"arm flush in a pocket",font=F(15),fill=INK)
d.text((x0,y0+h+30),"Plate ≈ 5 mm PETG, slips under the case lip at the corners.\nArm sits flush in the plate: back stays flat, nothing sticks out.\nAdds ~5 mm. Turntable is how portrait/landscape work.",font=F(16),fill=INK)
# ---- B: side section stack
bx,by=620,130
d.text((bx,80),"B  Edge-on section (scale x4)",font=FB(22),fill=INK)
k=4
layers=[("tablet 7.5",7.5,(70,110,200)),("case ~1",1,CASE),("plate 5, arm\nrecessed in it",5,ARM)]
x=bx
for name,t,c in layers:
    d.rectangle([x,by+20,x+t*k*2,by+300],fill=c,outline=INK)
    d.text((bx, by+310+layers.index((name,t,c))*20 if False else by+310), '', font=F(14))
    pass
    x+=t*k*2
d.text((bx,by+320),"blue: tablet 7.5\npale: your case ~1\norange: plate 5 mm,\narm sits inside it\n\nTotal ≈ 13.5 mm\n(now ≈ 8.5)",font=F(16),fill=INK)
# ---- C: arm detail
cx,cy=990,90
d.text((cx,cy-10),"C  The arm (one printed part + T-foot)",font=FB(22),fill=INK)
cy+=50; s2=3.0
# arm side profile horizontally
L=105*s2; t=4*s2*1.6
d.rounded_rectangle([cx+20,cy+60,cx+20+L,cy+60+t],radius=6,fill=ARM,outline=INK)
d.ellipse([cx+8,cy+50,cx+40,cy+82],fill=INK)
d.text((cx-10,cy+90),"hinge +\ndetent cam",font=F(14),fill=INK)
# notch on underside (inside face) at 42mm
nx=cx+20+42*s2; r=7.6*s2
d.chord([nx-r,cy+60+t-r*0.55,nx+r,cy+60+t+r*1.45],200,340,fill='white',outline=INK)
d.ellipse([nx-r,cy+60+t-r*0.4+2,nx+r,cy+60+t+r*1.6+2],outline=BAR,width=2)
d.text((nx-40,cy+60+t+r*1.8),"Ø15.5 notch\n(bar 15)",font=F(14),fill=INK)
# T-foot at end
fx=cx+20+L
d.rectangle([fx-6,cy+20,fx+6,cy+105],fill=ARM,outline=INK)
d.text((fx-70,cy+0),"T-foot pivots 90°",font=F(14),fill=INK)
d.text((cx,cy+200),"Detent steps:  0° folded  |  ~20° oven  |  ~65° desk  |  ~100° lap\nT-foot: folded along the arm = the ring end you have now;\nturned across = 12 cm wide foot for the lap.",font=F(16),fill=INK)
# ---- D: oven sequence
dy=640
d.text((40,dy),"D  Putting it on the oven (side view)",font=FB(22),fill=INK)
def scene(ox,title,arm_ang,on_bar,lift):
    d.text((ox+150,dy+40),title,font=FB(17),fill=INK)
    gy=dy+80; S=2.2
    gx=ox+250; d.rectangle([gx,gy,gx+10,gy+420],fill=(150,200,220))
    bxx=gx-29*S-7.5*S; byy=gy+260; r=7.5*S
    d.ellipse([bxx-r,byy-r,bxx+r,byy+r],fill=BAR,outline=INK)
    tx=bxx-r-15*S; ty=byy-110*S+(-lift)
    d.rectangle([tx,ty,tx+9*S,ty+155*S],fill=(70,110,200),outline=INK)
    d.rectangle([tx+9*S,ty,tx+15*S,ty+155*S],fill=PLATE,outline=INK)
    hx,hy=tx+15*S,byy-42*S-lift
    a=math.radians(arm_ang); ex,ey=hx+math.sin(a)*105*S,hy+math.cos(a)*105*S
    d.line([(hx,hy),(ex,ey)],fill=ARM,width=10); d.ellipse([hx-8,hy-8,hx+8,hy+8],fill=INK)
for i,(t,a,o,l) in enumerate([("1 arm to oven click",20,False,70),("2 lower over the bar",20,True,30),("3 hangs; bar in notch",20,True,0)]):
    scene(40+i*360,t,a,o,l)
d.text((1120,dy+80),"Arm open ~20°: behind-the-bar\nleg reaches ~36 mm back, glass\nis 44 mm back, so it never\ntouches the hot glass.\n\nTo remove: lift up, fold arm.\nOpening the door: the bar is\ntrapped in the V, so it can't\nslide off (but keep it off while\nthe oven is hot).",font=F(16),fill=INK)
d.text((40,1150),"Alternative if you'd rather: print a whole new case with the turntable built in (thinner, but replaces your clear case).",font=F(16),fill=GREY)
im.save('/tmp/tabcase/detail.png')
