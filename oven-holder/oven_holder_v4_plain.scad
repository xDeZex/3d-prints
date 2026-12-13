// Plain (bar-only) holder to pair with clamp v4: same width, leg and ledge.
include <oven_holder_v4.scad>
view4 = "none"; viewp = "print";

plain_bore = 7.8;   // bar top touches here, so the hook centre sits 0.3 below the bar axis, like the clamp
clamp_gap  = 0.5;   // gap seen above the bar in the clamp's 8.3 hook (a fingernail)
drop_c     = clamp_gap - (saddle_r - bar_d/2);   // clamp's centre height: -0.3
strut_z    = -28;   // brace to the glass below the bar; without it the holder swings away under the tablet
glass_gap  = standoff_len;   // back of bar to glass, 30

module plain4() difference() {
    union() {
        body(0);
        yz(-clip_w/2, clip_w/2) hull() {
            translate([-Rc+2.8, -2]) circle(2.5);
            translate([-(bar_d/2+glass_gap)+2.5, strut_z]) circle(2.5);
        }
    }
    xcyl(0, clip_w+2, plain_bore);
    yz(-clip_w, clip_w) translate([-plain_bore, -60]) square([2*plain_bore, 60]);   // open below: drops on
}
module side(z) projection() multmatrix([[0,1,0,0],[0,0,1,0],[1,0,0,0]]) translate([0,0,z]) children();

if (viewp=="print") rotate([0,-90,0]) translate([clip_w/2,0,0]) plain4();
if (viewp=="lower") intersection() { translate([0,0,drop_c+lift]) plain4(); union() { xcyl(0,100,bar_d/2-0.01); translate([-50,-bar_d/2-glass_gap-4,-100]) cube([100,4,200]); } }
if (viewp=="overlay") {   // looking along the bar: x = toward the front, y = up
    color([0.95,0.45,0.1]) linear_extrude(1) side(drop_c) translate([-xc,0,0]) clamp4();
    color([0.1,0.65,0.25,0.55]) translate([0,0,3]) linear_extrude(1) side(drop_c) plain4();
    color([0.6,0.6,0.63,0.8]) translate([0,0,6]) linear_extrude(1) circle(bar_d/2);
    color([0.5,0.75,0.82]) translate([-bar_d/2-glass_gap-3,-60,0]) cube([3,100,1]);
}
