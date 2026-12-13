// Draft 4: slim screwless standoff clamp. Fitting surfaces = fit-test gauge 2 (and its hook).
//
// Rough strength check, PETG E = 2000 MPa, yield about 50 MPa, design load 8 N at the ledge
// (5 N finger + share of a 0.48 kg tablet, rounded up), solid section (6 walls):
//   leg   10 x 5, 43 long : M = 0.35 Nm, stress 6M/(b t^2) = 8 MPa, tip 1.1 mm (0.7 mm at 5 N)
//   crown 10 x 8          : M = 0.5 Nm, stress 5 MPa, turn about the bar < 1 deg
//   jaws  3 thick, 5 long : 25 N couple force, stress about 6 MPa (across layers), bend < 0.05 mm
include <oven_holder_v3.scad>
view3 = "none"; view4 = "part";

clip_w  = 10;     // along the bar: ring, leg, ledge and side frame (v3 20)
clip_t  = 5.5;    // ring outer radius 13.3, wall 5 over the 8.3 hook (v3 6)
leg_t   = 5;      // v3 6
ledge_t = 3.5;    // v3 5
lip_t   = 3;      // v3 3.5
jaw_t   = 3;      // v3 about 7-10
jaw_end = 5.5;    // into the standoff width: gauge land to 4.5 + 1 lead-in (v3 16)
crown_z = 17;     // top of the thickened part over the bar

wx0 = xs - side_gap - clip_w;    // near face of the part

module bands4(c) {
    polygon([[back_y, cht(c)], [front_y, cht(c)], [front_y, cht(c)+jaw_t], [back_y, cht(c)+jaw_t]]);
    polygon([[back_y, chb(back_y,c)], [front_y, chb(front_y,c)], [front_y, chb(front_y,c)-jaw_t], [back_y, chb(back_y,c)-jaw_t]]);
}
module window() hull()      // lightening hole; a 1.5 mm rim stays as the stop against the standoff's side
    for (y=[back_y+3, -12]) translate([y, chb(y,grip)+1.5]) square([0.01, cht(grip)-chb(y,grip)-3]);

module clamp4() difference() {
    union() {
        body(xc);
        yz(wx0, xs-side_gap) difference() { hull() bands4(grip); window(); }     // side frame
        yz(xs-side_gap-0.01, xs+jaw_end) bands4(grip);                            // jaws
        yz(wx0, xs-side_gap) hull() {                                             // crown over the bar
            intersection() { circle(Rc); translate([-20, 0]) square([40, 20]); }
            translate([-10, cht(grip)]) square([2, crown_z-cht(grip)]);
        }
    }
    yz(xc-60, xs+60) { corridor(); }
    seg(-side_gap, grip, land1-0.5, grip);                 // the gauge's land
    seg(land1-0.5, grip, jaw_end+0.02, grip+1);            // lead-in
}
module print4() rotate([0,-90,0]) translate([-wx0,0,0]) clamp4();

if (view4=="part") clamp4();
if (view4=="print") print4();
if (view4=="clash") intersection() { translate([-off,0,lift]) clamp4(); env(); }
if (view4=="clash_path") intersection() { translate([-off,0,lift]) clamp4(); union() { bar(); standoff1(1); glass(); } }
if (view4=="lost") difference() { yz(xs-0.4, xs+3.9) difference() { bands(grip); corridor(); } clamp4(); }
if (view4=="extra") intersection() { clamp4(); yz(xs-0.4, xs+3.9) union() { channel(grip-0.001, -60, -0.001); corridor(); } }
