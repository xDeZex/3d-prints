// Oven tablet holder, draft 2 - discussion model, NOT print-ready.
// Two independent holders. Modelled with front = +Y and mirrored at the end: the viewer
// stands at -Y and +X is the viewer's right. Bar axis = X axis, Z up.

/* oven */
bar_d        = 15;    // ruler
standoff_len = 30;    // door glass to back of bar (measured)
standoff_t_oven = 14; // thickness at the glass end (measured)
standoff_t_bar  = 9;  // thickness at the handle end (measured)
standoff_w   = 40;    // along the bar (photo estimate)
standoff_cc  = 430;   // between inner faces (photo estimate)
standoff_top_below_bar_top = 2.5; // flat top sits this far under the bar's top (measured: 2 or 3)
drop_min     = 2;     // the clamp channel fits any drop in this range; the set screw takes up the play
drop_max     = 3;
// ASSUMED: underside tapers linearly
/* tablet */
tab_w        = 235.7;
tab_h        = 154.5;
T            = 10;    // tablet with case, thickness (measured)
case_side    = 1.5;   // GUESS
lean         = 26;
tab_cx       = 115;   // tablet centre along the bar (tablet can be slid in the ledges)
plain_x      = 25;    // plain holder centre, place anywhere
/* holder */
bore_play    = 0.3;
clip_t       = 5;
clip_w       = 20;
mouth_ang    = 115;   // plain holder snap mouth, faces down
side_gap     = 0.5;   // clamp holder to standoff side face
jaw_gap      = 0.25;  // jaws to standoff, top and bottom
jaw_reach    = 20;    // jaws along the standoff width
jaw_top      = 6;     // top jaw thickness
jaw_bot_z    = 15;    // bottom jaw underside, below the bar axis
screw_pilot  = 2.7;   // pilot for an M3 grub screw up through the bottom jaw (tapes itself in)
screw_y      = 24;    // screw position behind the bar axis
screw_dx     = 10;    // screw position into the standoff width
jaw_y_oven   = 4.5;   // jaws stop this far from the glass
leg_t        = 6;
ledge_t      = 5;
ledge_play   = 0.8;
lip_t        = 3.5;
lip_h        = 7;

part = "scene";
$fn = 96;

Ri      = bar_d/2 + bore_play;
Rc      = Ri + clip_t;
ztop    = bar_d/2 - standoff_top_below_bar_top;
yb      = -bar_d/2;                   // standoff handle end
glass_y = bar_d/2 + standoff_len;     // glass is at y = -glass_y
H       = tab_h + 2*case_side;
W       = tab_w + 2*case_side;
s_top   = (Rc*cos(lean) + glass_y)/sin(lean);
s_bot   = s_top - H;
xs      = standoff_cc/2;
xc      = xs - side_gap - clip_w/2;   // clamp holder's clip centre
ch_top  = bar_d/2 - drop_min + jaw_gap;          // channel ceiling
zj      = ch_top + jaw_top;
function zu(y, top=ztop) = top - (standoff_t_bar + (standoff_t_oven-standoff_t_bar)*(yb-y)/standoff_len);
function ch_bot(y) = zu(y, bar_d/2 - drop_max) - jaw_gap;
echo(s_top=s_top, s_bot=s_bot, jaw_front_thk=ch_bot(-Ri)+jaw_bot_z, jaw_back_thk=ch_bot(-glass_y+jaw_y_oven)+jaw_bot_z);

module tf() multmatrix([[1,0,0,0],[0,cos(lean),-sin(lean),0],[0,sin(lean),cos(lean),0],[0,0,0,1]]) children();
module sbox(x, w, n0, n1, s0, s1) tf() translate([x-w/2, n0, s0]) cube([w, n1-n0, s1-s0]);
module xcyl(x, w, r) translate([x-w/2,0,0]) rotate([0,90,0]) cylinder(r=r, h=w);
module yz(x0, x1) translate([x0,0,0]) rotate([90,0,90]) linear_extrude(x1-x0) children();  // 2D (y,z)

module body(x) {                      // ring + leg + J ledge, common to both
    xcyl(x, clip_w, Rc);
    sbox(x, clip_w, Rc-leg_t, Rc, s_bot-ledge_t, 0);
    sbox(x, clip_w, Rc-leg_t, Rc+T+ledge_play+lip_t, s_bot-ledge_t, s_bot);
    sbox(x, clip_w, Rc+T+ledge_play, Rc+T+ledge_play+lip_t, s_bot-ledge_t, s_bot+lip_h);
}
module plain() difference() {
    body(0);
    xcyl(0, clip_w+2, Ri);
    yz(-clip_w, clip_w) intersection() {      // mouth: cut only the ring, not the leg further out
        circle(Rc+0.1);
        polygon([[0,0], 40*[cos(270-mouth_ang/2), sin(270-mouth_ang/2)], [0,-40], 40*[cos(270+mouth_ang/2), sin(270+mouth_ang/2)]]);
    }
}
module clamp() difference() {         // in place: beside the right standoff
    union() {
        body(xc);
        yz(xc-clip_w/2, xs+jaw_reach) translate([-glass_y+jaw_y_oven, -jaw_bot_z]) square([glass_y-jaw_y_oven-Ri+0.5, zj+jaw_bot_z]);
    }
    xcyl(xc, 200, Ri);
    yz(xc-60, xc+60) translate([-Ri, -60]) square([2*Ri, 60]);   // open saddle: lowers onto the bar, no snap
    // standoff channel, open along X so it slides on sideways
    yz(xs-side_gap, xs+60) polygon([[-60, ch_top], [2, ch_top], [2, ch_bot(2)], [-60, ch_bot(-60)]]);
    translate([xs+screw_dx, -screw_y, -jaw_bot_z-1]) cylinder(d=screw_pilot, h=jaw_bot_z+ch_bot(-screw_y)+2);
}

module tablet() {
    color([0.15,0.35,0.8]) sbox(tab_cx, W, Rc+0.01, Rc+T, s_bot+0.01, s_top);
    color([0.05,0.08,0.15]) sbox(tab_cx, W-24, Rc+T, Rc+T+0.1, s_bot+12, s_top-12);
}
module bar()   color([0.8,0.8,0.82]) xcyl(0, standoff_cc+2*standoff_w+30, bar_d/2);
module standoff1(m) translate([m*(xs+standoff_w/2), 0, 0]) yz(-standoff_w/2, standoff_w/2)
    polygon([[-5, ztop], [-glass_y, ztop], [-glass_y, zu(-glass_y)], [-5, zu(-5)]]);
module standoffs() color([0.45,0.45,0.48]) for (m=[-1,1]) standoff1(m);
module glass() color([0.55,0.8,0.85,0.35]) translate([-270, -glass_y-4, -110]) cube([540, 4, 240]);
module holders() { color([0.95,0.45,0.1]) clamp(); color([0.2,0.7,0.3]) translate([plain_x,0,0]) plain(); }
module below_x(x) intersection() { children(); translate([x-600,-200,-200]) cube([600,400,400]); }

// print orientation: bar axis vertical, layers follow the C; the clip end on the bed
module print_clamp() rotate([0,-90,0]) translate([-(xc-clip_w/2),0,0]) clamp();
module print_plain() rotate([0,-90,0]) translate([clip_w/2,0,0]) plain();

if (part=="print_clamp") print_clamp();
if (part=="print_plain") print_plain();
if (part=="parts") { color([0.95,0.45,0.1]) print_clamp(); color([0.2,0.7,0.3]) translate([0,85,0]) print_plain(); }
mirror([0,1,0]) {
    if (part=="scene") { holders(); bar(); standoffs(); tablet(); glass(); }
    if (part=="profile") {   // cut at the set screw; the outer color() also paints the cut faces
        color([0.95,0.45,0.1]) render() below_x(xs+screw_dx) clamp();
        color([0.75,0.75,0.78]) render() below_x(xs+screw_dx-0.1) bar();
        color([0.45,0.45,0.48]) render() below_x(xs+screw_dx+0.1) standoff1(1);
        color([0.15,0.35,0.8]) render() below_x(xs+screw_dx-0.2) tablet();
        color([0.55,0.8,0.85]) render() below_x(xs+screw_dx) glass(); }
    // single bodies for viewer_v2.html
    if (part=="v_clamp") clamp();
    if (part=="v_plain") plain();
    if (part=="v_bar") bar();
    if (part=="v_standoffs") standoffs();
    if (part=="v_glass") glass();
    if (part=="v_tablet") sbox(tab_cx, W, Rc+0.01, Rc+T, s_bot+0.01, s_top);
    if (part=="v_screen") sbox(tab_cx, W-24, Rc+T, Rc+T+0.1, s_bot+12, s_top-12);
    if (part=="closeup") { color([0.95,0.45,0.1]) clamp(); bar(); color([0.45,0.45,0.48,0.55]) standoff1(1); }
    // checks
    if (part=="clash_clamp") intersection() { clamp(); union() { bar(); standoffs(); glass(); tablet(); } }
    if (part=="clash_plain") intersection() { translate([plain_x,0,0]) plain(); union() { bar(); glass(); tablet(); } }
    if (part=="slide") intersection() { translate([-off,0,0]) clamp(); union() { bar(); standoffs(); glass(); } }
    if (part=="lower") intersection() { translate([-60,0,off]) clamp(); union() { bar(); standoffs(); glass(); } }
}
off = 0;
