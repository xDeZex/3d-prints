from PIL import Image, ImageDraw, ImageFont
import math
W,H=1600,1150
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
INK=(30,30,30); TAB=(70,110,200); P=(220,90,30); Y=(230,170,0); BAR=(140,140,140); GL=(150,200,220); RED=(200,30,30); SO=(175,175,175)
d.text((30,20),"Your idea, cleaned up: a tab under the handle's standoff stops the swing",font=FB(30),fill=INK)
# ---- side view
d.text((40,80),"A  Side view at the clip next to the standoff",font=FB(22),fill=INK)
k=3.4; gx=650; d.rectangle([gx,120,gx+12,760],fill=GL); d.text((gx+18,130),"oven",font=F(15),fill=INK)
bcx=gx-29*k-7.5*k; bcy=440; r=7.5*k
# standoff (behind the clip plane, drawn lighter)
d.rectangle([bcx,bcy-6*k,gx,bcy+6*k],fill=SO,outline=INK)
d.text((bcx+40,bcy-6*k-24),"standoff (bar → oven)",font=F(15),fill=INK)
a=math.radians(26); up=(math.sin(a),-math.cos(a)); n=(-math.cos(a),-math.sin(a))
cp=(bcx-r*math.cos(a),bcy-r*math.sin(a)); L=157*k; T=9*k; t=3*k
d.pieslice([bcx-r-t,bcy-r-t,bcx+r+t,bcy+r+t],100,420,fill=P,outline=INK)
bot=(cp[0]-up[0]*0.36*L,cp[1]-up[1]*0.36*L)
d.line([cp,bot],fill=P,width=int(t))
lip=(bot[0]+n[0]*14*k,bot[1]+n[1]*14*k); d.line([bot,lip],fill=P,width=int(t)); d.line([lip,(lip[0]+up[0]*6*k,lip[1]+up[1]*6*k)],fill=P,width=int(t))
# yellow tab: from clip bottom, back under standoff
tx0=bcx+2; ty=bcy+6*k+t/2+1
d.line([(bcx,bcy+r+t/2),(bcx+r,bcy+6*k+t/2+1)],fill=Y,width=int(t))
d.line([(bcx+r,ty),(bcx+r+22*k,ty)],fill=Y,width=int(t))
d.ellipse([bcx-r,bcy-r,bcx+r,bcy+r],fill=BAR,outline=INK)
d.polygon([(cp[0]+up[0]*0.64*L,cp[1]+up[1]*0.64*L),bot,(bot[0]+n[0]*T,bot[1]+n[1]*T),(cp[0]+up[0]*0.64*L+n[0]*T,cp[1]+up[1]*0.64*L+n[1]*T)],fill=TAB,outline=INK)
# arrows
d.line([(lip[0]-30,lip[1]-60),(lip[0]+30,lip[1]-30)],fill=RED,width=4); d.text((lip[0]-150,lip[1]-90),"press / weight",font=F(15),fill=RED)
d.arc([bcx-r-60,bcy-r-60,bcx+r+60,bcy+r+60],100,150,fill=RED,width=4)
d.line([(bcx+r+22*k-10,ty+14),(bcx+r+22*k-10,ty-4)],fill=RED,width=4)
d.text((bcx+r+5,ty+18),"tab is pushed UP into the\nstandoff's underside: blocked",font=F(15),fill=INK)
d.text((40,790),"The clip wants to turn (ledge back and down). That lifts its\nback-bottom edge, and the yellow tab there jams against the\nbottom of the standoff, so it can't turn. Metal against plastic,\nno grip needed. Tab sits ~1 mm under it so it snaps on freely.",font=F(17),fill=INK)
# ---- top view
d.text((830,80),"B  Seen from above",font=FB(22),fill=INK)
s=1.35; ox=850; by=330
d.rectangle([ox,by+120,ox+700,by+132],fill=GL); d.text((ox+600,by+138),"oven",font=F(15),fill=INK)
d.rectangle([ox,by-10,ox+700,by+10],fill=BAR,outline=INK)
for sx in (ox+60,ox+640):
    d.rectangle([sx-15,by+10,sx+15,by+120],fill=SO,outline=INK)
d.text((ox+665,by+90),"standoff",font=F(14),fill=INK)
# holder: clip at right standoff with tab, rail to left clip
c1=ox+600; c2=c1-250*s
d.rectangle([c2-10,by-14,c1+10,by+14],outline=P,width=5)
for c in (c1,c2): d.rectangle([c-10,by-18,c+10,by+18],fill=P,outline=INK)
d.line([(c1+5,by+18),(c1+5,by+30),(c1+40,by+30),(c1+40,by+60)],fill=Y,width=7)
d.text((c1-80,by+70),"tab hooks\nunder it",font=F(14),fill=INK)
# tablet outline in front
d.rectangle([c1-238*s-15,by-60,c1-15,by-26],outline=TAB,width=3); d.text((c1-238*s,by-90),"tablet in front of the bar",font=F(14),fill=TAB)
d.text((c2-20,by+30),"clips joined by a rail\n(one piece, ~25 cm)",font=F(14),fill=INK)
d.text((830,600),"Question: where does the tablet go?\n\n1  Next to one standoff (as drawn): one piece\n   ~25 cm, fits the printer, tablet sits off-centre.\n\n2  Centred on the door: rail reaches ~33 cm to the\n   standoff, too long for the 26 cm bed, so two\n   parts joined, or a tab at both standoffs.\n\nNeeded: standoff size and the gap from its\nunderside to where the clip sits.",font=F(17),fill=INK)
im.save('/tmp/tabcase/tab.png')
