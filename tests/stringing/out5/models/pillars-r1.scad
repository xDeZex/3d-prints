// Retraction tower R1: pillars2 geometry (two 6 mm pillars, 30 mm apart centre to centre,
// 50 x 16 mm 1 mm base, pillar footprints >= 4 mm inside, 1 mm 45-degree foot fillet),
// built 60 mm tall in 6 segments of 10 mm; 0.6 mm-deep grooves centred at absolute Z 10,20,30,40,50
// mark the segment bounds (segment k = Z (k-1)*10 .. k*10).
seg=10; n=6; d=6; gap=30; base=1; bx=50; by=16; foot=1;
difference(){
  union(){
    translate([-bx/2,-by/2,0]) cube([bx,by,base]);
    for(x=[-gap/2,gap/2]) translate([x,0,0]) {
      cylinder(d=d,h=n*seg,$fn=48);
      translate([0,0,base-0.01]) cylinder(d1=d+2*foot,d2=d,h=foot,$fn=48);
    }
  }
  for(x=[-gap/2,gap/2], i=[1:n-1]) translate([x,0,i*seg-0.2])
    difference(){ cylinder(d=d+1,h=0.4,$fn=48); cylinder(d=d-1.2,h=0.4,$fn=48); }
}
