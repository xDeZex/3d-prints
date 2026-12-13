from PIL import Image, ImageDraw, ImageFont
import math
W,H=1600,1180
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
def F(s): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def FB(s): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
INK=(30,30,30); TAB=(70,110,200); ARM=(220,90,30); BAR=(120,120,120); GL=(150,200,220)
d.text((30,20),"Idea: the kickstand arm IS the oven hook",font=FB(34),fill=INK)
d.text((30,64),"Printed PETG back plate gripping the case corners (no tape on TPU), turntable + hinged arm. Detent steps: closed / oven / ~65° desk / lap.",font=F(20),fill=INK)
S=2.2  # px per mm
def tablet_side(x0,y0,ang,L=155,T=9):
    # tablet seen from side, bottom edge at (x0,y0), leaning back by ang deg from vertical
    a=math.radians(ang); ux,uy=math.sin(a),-math.cos(a); nx,ny=math.cos(a),math.sin(a)
    p=[(x0,y0),(x0+ux*L*S,y0+uy*L*S),(x0+ux*L*S+nx*T*S,y0+uy*L*S+ny*T*S),(x0+nx*T*S,y0+ny*T*S)]
    d.polygon(p,fill=TAB,outline=INK)
    return (ux,uy,nx,ny)
def arm(hx,hy,ang_from_down,L,width=7):
    a=math.radians(ang_from_down); tx,ty=hx+math.sin(a)*L*S,hy+math.cos(a)*L*S
    d.line([(hx,hy),(tx,ty)],fill=ARM,width=int(width*S/1.4)); d.ellipse([hx-9,hy-9,hx+9,hy+9],fill=INK)
    return tx,ty
# ---- panel 1: oven
px=80; d.text((px,120),"1  Oven: arm straddles the bar",font=FB(24),fill=INK)
gx=px+330; d.rectangle([gx,170,gx+14,900],fill=GL); d.text((gx+20,180),"door glass",font=F(16),fill=INK)
bx,by=gx-29*S-8*S,560  # bar centre: 29mm gap to glass
r=7.5*S; d.ellipse([bx-r,by-r,bx+r,by+r],fill=BAR,outline=INK); d.text((bx-60,by+24),"bar Ø15",font=F(16),fill=INK)
tx0=bx-r-9*S  # tablet front face x
d.rectangle([tx0,by-110*S/1.0*0.9,tx0+9*S,by+60*S],fill=TAB,outline=INK)
hx,hy=bx-r,by-42*S
d.rectangle([tx0+9*S,hy-30,tx0+9*S+6,hy+30],fill=(240,200,170),outline=INK)
arm(hx+4,hy,22,95)
# saddle notch mark
d.arc([bx-r-6,by-r-6,bx+r+6,by+r+6],200,340,fill=ARM,width=4)
d.text((px,800),"Tablet hangs in front of the bar, the\narm drops behind it: the bar sits in the\nV (a saddle notch on the arm's inside\nlocks it). Weight closes the V, so no\nclip force. Door can't flick it off.",font=F(17),fill=INK)
# ---- panel 2: desk
px=560; d.text((px,120),"2  Desk: same arm at ~65°",font=FB(24),fill=INK)
y0=760; d.line([(px,y0),(px+420,y0)],fill=INK,width=3)
tablet_side(px+80,y0,22,L=155)
a=math.radians(22); hx2=px+80+math.sin(a)*100*S+math.cos(a)*9*S; hy2=y0-math.cos(a)*100*S
# arm from hinge to table
dx=None
tx,ty=arm(hx2,hy2,-0,0)
L=math.hypot(0, y0-hy2)/S
ang=math.degrees(math.asin(min(1,0.55)))
d.line([(hx2,hy2),(hx2+105*S*0.55,y0)],fill=ARM,width=10); d.ellipse([hx2-9,hy2-9,hx2+9,hy2+9],fill=INK)
d.text((px,800),"Turntable on the plate: 90° clicks\nfor landscape and portrait, as in\nyour photos. Ring end kept as a\nfinger loop / wall hanger.",font=F(17),fill=INK)
# ---- panel 3: lap
px=1080; d.text((px,120),"3  Lap: wide foot on both thighs",font=FB(24),fill=INK)
y0=700
d.chord([px+10,y0-40,px+460,y0+120],180,360,fill=(235,225,210),outline=INK); d.text((px+170,y0+30),"thighs",font=F(16),fill=INK)
tablet_side(px+90,y0-36,35,L=155)
a=math.radians(35); hx3=px+90+math.sin(a)*110*S+math.cos(a)*9*S; hy3=y0-36-math.cos(a)*110*S
d.line([(hx3,hy3),(hx3+60*S,y0-34)],fill=ARM,width=10); d.ellipse([hx3-9,hy3-9,hx3+9,hy3+9],fill=INK)
d.line([(hx3+60*S-50,y0-34),(hx3+60*S+50,y0-34)],fill=ARM,width=14)
d.text((hx3+60*S-60,y0-70),"T-foot",font=F(16),fill=ARM)
d.text((px,800),"A thin tip digs in and tips over\n(Surface Pro 1-2 lesson). The ring end\nbecomes a fold-out T-foot ~12 cm wide\nresting across both thighs, flat-\nstored along the arm when closed.",font=F(17),fill=INK)
d.text((30,955),"Open: hinge height on the plate (sets how high it hangs), T-foot vs plain ring for lap. Only fixed numbers: bar Ø15, 29 mm to glass.",font=F(17),fill=(110,110,110))
y=1000
for a,b in [('Inspirations', ''), ('Mobilis / Getac rotating strap+kickstand', '360° disc carrying the arm: portrait + landscape from one part'), ('RAM Hand-Stand', "grips the tablet's corners instead of adhesive: our plate clips the case"), ('Tablet Turret (Thangs) / MakerWorld 2677579', 'print-in-place hinge with stepped detents, holds angle under load'), ('Belkin cabinet mount, towel-bar hangers', 'thin hook tongue; 16 mm bar hangers exist but assume 60 mm behind bar, we have 29'), ('Oven handle clips (MakerWorld)', 'PETG/ASA, not PLA, near the oven'), ('Surface Pro 3 / ZUGU', "wide foot = lapability; ZUGU's magnet fridge mount slid down, so hook > magnet")]:
    if not b: d.text((30,y),a,font=FB(20),fill=INK); y+=28; continue
    d.text((40,y),'• '+a+': ',font=FB(16),fill=INK); w=d.textlength('• '+a+': ',font=FB(16)); d.text((40+w,y),b,font=F(16),fill=INK); y+=24

im.save('/tmp/tabcase/concept.png')
