// Stringing pillars v2: same pillars as tower.scad (two 6 mm pillars, 30 mm gap, 6x5 mm segments,
// 0.6 mm grooves at segment bounds), on a larger 1 mm base (50 x 16 mm, pillar footprints >= 4 mm inside)
// with a 1 mm 45-degree foot fillet so the pillars cannot break off the base.
seg=5; n=6; d=6; gap=30; base=1; bx=50; by=16; foot=1;
difference(){
  union(){
    translate([-bx/2,-by/2,0]) cube([bx,by,base]);
    for(x=[-(gap+d)/2,(gap+d)/2]) translate([x,0,0]) {
      cylinder(d=d,h=base+n*seg,$fn=48);
      translate([0,0,base-0.01]) cylinder(d1=d+2*foot,d2=d,h=foot,$fn=48);
    }
  }
  for(x=[-(gap+d)/2,(gap+d)/2], i=[1:n-1]) translate([x,0,base+i*seg-0.2])
    difference(){ cylinder(d=d+1,h=0.4,$fn=48); cylinder(d=d-1.2,h=0.4,$fn=48); }
}
