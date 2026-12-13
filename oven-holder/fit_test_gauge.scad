// Screwless fit test: a thin slice of the draft-2 standoff clamp. NOT the holder.
// Same channel maths as oven_holder_v2.scad; only the clearance per face differs between the three.
include <oven_holder_v2.scad>
part = "none";            // switches the v2 scene off

fit       = "plate";      // "plate" | "one" | "seated" | "approach"
variant   = 2;
clear     = [0.4, 0.15, -0.1];  // per face, top and underside; negative = press fit. ID = number of holes
web_t     = 1.2;          // side plate, against the standoff's side face
jaw_len   = 5;            // how far the jaws reach over/under the standoff
band      = 2;            // jaw thickness
ring_w    = 3;          // hook over the bar: radial width and thickness
ring_t    = 1.6;            // must stay under web_t + side_gap (1.7)
saddle_r  = 8.3;          // relief over the bar (real clamp 7.8): the gap seen above the bar gives the drop
                          // gap = saddle_r - bar_d/2 + 2.5 - real drop, so 1.3 / 0.8 / 0.3 for drop 2 / 2.5 / 3
back_y    = -glass_y + jaw_y_oven;
front_y   = -Ri + 0.5;    // same as the real clamp

function cht(c) = ztop + c;
function chb(y, c) = zu(y) - c;

module channel(c, y0=-60, y1=2) polygon([[y0, cht(c)], [y1, cht(c)], [y1, chb(y1,c)], [y0, chb(y0,c)]]);
module bands(c) {
    polygon([[back_y, cht(c)], [front_y, cht(c)], [front_y, cht(c)+band], [back_y, cht(c)+band]]);
    polygon([[back_y, chb(back_y,c)], [front_y, chb(front_y,c)], [front_y, chb(front_y,c)-band], [back_y, chb(back_y,c)-band]]);
}
module corridor() { circle(saddle_r); translate([-saddle_r, -60]) square([2*saddle_r, 60]); }
module web(c, n) difference() {
    union() {
        hull() bands(c);
        hook();
    }
    corridor();
    for (i=[0:n-1]) translate([back_y+5+4*i, (cht(c)+chb(back_y+5,c))/2]) circle(d=2.4);
}
module hook() difference() { circle(saddle_r+ring_w); translate([-30,-30]) square([60,30]); }  // upper half ring
module gauge(v) {   // as printed: X = toward the handle, Y = up on the oven, Z = along the bar
    linear_extrude(web_t) web(clear[v-1], v);
    linear_extrude(ring_t) difference() { hook(); corridor(); }
    linear_extrude(web_t+jaw_len) difference() { bands(clear[v-1]); corridor(); }
}
// same axes as the v2 model (front = +y, mirrored), off = distance left of seated
module placed(v, off=0, up=0) mirror([0,1,0]) translate([xs-side_gap-web_t-off, 0, up]) rotate([90,0,90]) gauge(v);
module oven() { mirror([0,1,0]) { bar(); color([0.45,0.45,0.48,0.6]) standoff1(1); } }

if (fit=="plate") for (v=[1:3]) translate([0, (v-1)*27, 0]) gauge(v);
if (fit=="one") gauge(variant);
if (fit=="seated") { color([0.95,0.45,0.1]) placed(variant); oven(); }
if (fit=="approach") { color([0.95,0.45,0.1]) placed(variant, 30); oven(); }
if (fit=="clash") intersection() { placed(variant, off, lift); mirror([0,1,0]) { bar(); standoff1(1); } }
lift = 0;
