// Draft 3: the standoff clamp holder only, screwless. Fitting surfaces are fit-test gauge 2.
include <fit_test_gauge.scad>
part = "none"; fit = "none";     // switch the included scenes off

clip_t    = 6.5;                 // outer radius 14.3 = 6 mm of wall over the 8.3 hook (not a fitting surface)
grip      = clear[1];            // gauge 2: 0.15 per face
relief    = 0.5;                 // extra per face between the two lands
land1     = 5;                   // same length as the gauge's jaws
relief_to = 11;                  // second land starts here
land2_to  = 14.5;
reach     = 16;                  // jaw end; the last 1.5 mm is the lead-in chamfer
jaw_low   = 15;                  // bottom jaw underside below the bar axis

view3 = "part";                  // "part" | "print" | "scene" | "plate" | checks

module ch(x, c) translate([x, 0, 0]) rotate([90,0,90]) linear_extrude(0.01) channel(c);
module seg(x0, c0, x1, c1) hull() { ch(xs+x0, c0); ch(xs+x1-0.01, c1); }

module clamp3() difference() {
    union() {
        body(xc);
        yz(xc-clip_w/2, xs+reach) translate([back_y, -jaw_low]) square([front_y-back_y, jaw_low+Rc]);   // block and jaws
        yz(xc-clip_w/2, xc+clip_w/2) translate([front_y-1, 0]) square([1-front_y, Rc]);                 // thicker crown
    }
    yz(xc-60, xs+60) corridor();                       // gauge hook: r 8.3, open downwards
    seg(-side_gap, grip, land1-0.5, grip);             // land 1 = the gauge
    seg(land1-0.5, grip, land1, grip+relief);
    seg(land1, grip+relief, relief_to-0.5, grip+relief);
    seg(relief_to-0.5, grip+relief, relief_to, grip);
    seg(relief_to, grip, land2_to, grip);              // land 2
    seg(land2_to, grip, reach+0.02, grip+1);           // lead-in
}
module print3() rotate([0,-90,0]) translate([-(xc-clip_w/2),0,0]) clamp3();
module env() { bar(); standoff1(1); glass(); tablet(); }

if (view3=="part") clamp3();
if (view3=="print") print3();
if (view3=="scene") mirror([0,1,0]) { color([0.95,0.45,0.1]) clamp3(); bar(); color([0.45,0.45,0.48,0.6]) standoff1(1); }
if (view3=="scene_t") mirror([0,1,0]) { color([0.95,0.45,0.1]) clamp3(); bar(); color([0.45,0.45,0.48]) standoff1(1); tablet(); glass(); }
if (view3=="clash") intersection() { translate([-off,0,lift]) clamp3(); env(); }
if (view3=="clash_path") intersection() { translate([-off,0,lift]) clamp3(); union() { bar(); standoff1(1); glass(); } }
// gauge-2 carry-over: must both be empty
if (view3=="lost") difference() { yz(xs-0.4, xs+4.4) difference() { bands(grip); corridor(); } clamp3(); }
if (view3=="extra") intersection() { clamp3(); yz(xs-0.4, xs+4.4) union() { channel(grip-0.001, -60, -0.001); corridor(); } }
