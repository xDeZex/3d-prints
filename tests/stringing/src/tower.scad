// PETG temp/stringing tower: base 1 mm, two 6 mm pillars 30 mm apart (gap),
// six 5 mm segments (250..225 C top-down set by layer_change_gcode), 0.6 mm grooves mark segment bounds.
seg=5; n=6; d=6; gap=30; base=1;
module pillar() for(i=[0:n-1]) translate([0,0,base+i*seg])
  union(){ cylinder(d=d,h=seg,$fn=48); if(i>0) translate([0,0,-0.01]) cylinder(d=d,h=0,$fn=48); }
difference(){
  union(){
    translate([-(gap/2+d), -d/2-1, 0]) cube([gap+2*d, d+2, base]);
    for(x=[-(gap+d)/2,(gap+d)/2]) translate([x,0,0]) cylinder(d=d,h=base+n*seg,$fn=48);
  }
  for(x=[-(gap+d)/2,(gap+d)/2], i=[1:n-1]) translate([x,0,base+i*seg-0.2])
    difference(){ cylinder(d=d+1,h=0.4,$fn=48); cylinder(d=d-1.2,h=0.4,$fn=48); }
}
