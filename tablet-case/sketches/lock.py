from PIL import Image, ImageDraw, ImageFont
import math
W,H=1600,1100
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
INK=(30,30,30); TAB=(70,110,200); P=(220,90,30); BAR=(140,140,140); GL=(150,200,220); GREY=(110,110,110); RED=(200,30,30); PAD=(60,60,60)
d.text((30,20),"Stopping the clip from turning: brace it against something fixed",font=FB(30),fill=INK)
d.text((30,62),"Tablet weight and a press low on the screen both turn the clip the same way (ledge swings back and down). Grip alone can't be trusted, so:",font=F(18),fill=INK)
def side(ox,title,brace):
    d.text((ox,110),title,font=FB(22),fill=INK)
    k=2.8; gx=ox+420; d.rectangle([gx,150,gx+12,760],fill=GL)
    bcx=gx-29*k-7.5*k; bcy=450; r=7.5*k
    d.rectangle([bcx,bcy-5*k,gx,bcy+5*k],fill=(170,170,170),outline=INK)
    a=math.radians(26); up=(math.sin(a),-math.cos(a)); n=(-math.cos(a),-math.sin(a))
    cp=(bcx-r*math.cos(a),bcy-r*math.sin(a)); L=157*k; T=9*k
    top=(cp[0]+up[0]*0.64*L,cp[1]+up[1]*0.64*L); bot=(cp[0]-up[0]*0.36*L,cp[1]-up[1]*0.36*L)
    t=3*k
    d.pieslice([bcx-r-t,bcy-r-t,bcx+r+t,bcy+r+t],100,420,fill=P,outline=INK)
    d.line([cp,bot],fill=P,width=int(t))
    lip=(bot[0]+n[0]*(9+5)*k,bot[1]+n[1]*(9+5)*k); d.line([bot,lip],fill=P,width=int(t))
    d.line([lip,(lip[0]+up[0]*6*k,lip[1]+up[1]*6*k)],fill=P,width=int(t))
    if brace=='glass':
        foot=(gx-2,bcy+70*k)
        d.line([(bcx,bcy+r),foot],fill=P,width=int(t)); d.rectangle([foot[0]-6,foot[1]-22,foot[0],foot[1]+22],fill=PAD)
        d.text((foot[0]-210,foot[1]+30),"brace leg, felt/TPU pad\npresses on the door",font=F(15),fill=INK)
    else:
        d.rectangle([bcx-4,bcy-5*k-t,gx-4,bcy-5*k],fill=P,outline=INK); d.rectangle([bcx-4,bcy+5*k,gx-4,bcy+5*k+t],fill=P,outline=INK)
        d.text((bcx-10,bcy+5*k+t+8),"fork hugs the standoff\n(top + bottom faces)",font=F(15),fill=INK)
    ell=(bot[0]+n[0]*4*k, bot[1]+n[1]*4*k)
    d.ellipse([bcx-r,bcy-r,bcx+r,bcy+r],fill=BAR,outline=INK)
    poly=[top,bot,(bot[0]+n[0]*T,bot[1]+n[1]*T),(top[0]+n[0]*T,top[1]+n[1]*T)]; d.polygon(poly,fill=TAB,outline=INK)
    # press arrow
    px,py=bot[0]+n[0]*T+up[0]*30-70,bot[1]+n[1]*T+up[1]*30
    d.line([(px,py),(px+60,py)],fill=RED,width=4); d.polygon([(px+60,py-8),(px+72,py),(px+60,py+8)],fill=RED)
    d.text((px-60,py+12),"press",font=F(15),fill=RED)
side(40,"A  Brace leg onto the door below the bar",'glass')
side(820,"B  Fork around the handle's standoffs",'stand')
d.text((40,790),"+ one small part, sits under the tablet\n+ any clip position along the bar\n− pad touches the door while you bake\n  (outer glass gets warm: ASA, not PETG)\n− depends on what's below the bar: glass ok, a gap is not",font=F(17),fill=INK)
d.text((820,790),"+ locks on the handle's own metal standoffs, square faces,\n  can't rotate at all; touches nothing hot\n+ still snaps on / slides off by hand\n− standoffs ~43 cm apart: a rail that wide is two prints\n  joined (bed is 26 cm), ledges in the middle under the tablet\n− needs the standoff size measured (my photo guess: ~40 mm)",font=F(17),fill=INK)
d.text((30,1000),"My pick: B. It's fully mechanical, and the oven can run with the holder on. A is the fallback if the long rail is ugly.",font=FB(19),fill=INK)
im.save('/tmp/tabcase/lock.png')
