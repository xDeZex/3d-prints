// Kitchen tablet oven holder - first discussion model, NOT print-ready.
// Modelled with front = +Y and mirrored at the end, so in the scene the viewer
// stands at -Y and +X is the viewer's right. Bar axis = X axis.

/* oven: measured */
bar_d        = 15;    // ruler
bar_glass    = 29;    // bar back to glass
/* oven: estimates / guesses */
standoff_cc  = 430;   // ~43 cm, taken here as the INNER faces distance
standoff_w   = 40;    // along the bar
standoff_h   = 15;    // GUESS; underside = -standoff_h/2 below the bar axis
/* tablet */
tab_w        = 235.7;
tab_h        = 154.5;
tab_t        = 7.5;   // 9.4 at camera (not modelled)
case_side    = 1.5;   // GUESS case wall around the edges
case_t       = 2.5;   // GUESS extra thickness of the case (incl. front edge)
lean         = 26;    // degrees back from vertical
/* holder */
bore_play    = 0.3;
clip_t       = 4;
clip_w       = 20;
mouth_ang    = 105;   // opening of the C
mouth_dir    = 195;   // mouth centre: 180 = straight back, 270 = down
clip_span    = 200;   // clip centre to clip centre
standoff_gap = 1;     // clip side face to standoff
leg_t        = 6;
rail_s       = -30;   // rail position along the tablet back, from the bar contact
rail_h       = 22;
ledge_t      = 5;
ledge_play   = 0.8;
lip_t        = 3.5;
lip_h        = 7;
tab_gap      = 1;     // tab top below standoff underside
tab_th       = 5;
tab_under    = 22;    // how far the tab reaches under the standoff (along bar)
tab_back     = 28;    // how far the tab reaches back from the bar axis

part = "scene";       // "scene" | "holder" | "context" | "clash"
$fn = 96;

/* derived */
Ri      = bar_d/2 + bore_play;
Rc      = Ri + clip_t;                       // tablet back plane = tangent to the clip
glass_y = bar_d/2 + bar_glass;               // behind the axis (-Y here)
H       = tab_h + 2*case_side;
W       = tab_w + 2*case_side;
T       = tab_t + case_t;
s_top   = (Rc*cos(lean) + glass_y)/sin(lean);  // top back edge touches the glass
s_bot   = s_top - H;
xs      = standoff_cc/2;                     // inner face of the right standoff
x1      = xs - standoff_gap - clip_w/2;      // clip beside the right standoff
x0      = x1 - clip_span;
xm      = (x0 + x1)/2;                       // tablet centre
part_len = (xs + tab_under) - (x0 - clip_w/2);
assert(part_len <= 256, "holder longer than the bed");
echo(s_top=s_top, s_bot=s_bot, part_len=part_len, tablet_offset_from_door_centre=xm);

// tablet frame: s = up along the tablet back, n = out toward the viewer
module tf() multmatrix([[1,0,0,0],[0,cos(lean),-sin(lean),0],[0,sin(lean),cos(lean),0],[0,0,0,1]]) children();
module sbox(xc, w, n0, n1, s0, s1) tf() translate([xc-w/2, n0, s0]) cube([w, n1-n0, s1-s0]);
module xcyl(xc, w, r) translate([xc-w/2,0,0]) rotate([0,90,0]) cylinder(r=r, h=w);

module sector(a0, a1, r)   // in the Y-Z plane, angle from +Y (front) toward +Z
    rotate([90,0,90]) linear_extrude(100, center=true)
        polygon(concat([[0,0]], [for (i=[0:12]) let(a=a0+(a1-a0)*i/12) r*[cos(a), sin(a)]]));

module holder() {
    difference() {
        union() {
            for (x=[x0,x1]) {
                xcyl(x, clip_w, Rc);
                sbox(x, clip_w, Rc-leg_t, Rc, s_bot-ledge_t, 0);                       // leg
                sbox(x, clip_w, Rc-leg_t, Rc+T+ledge_play+lip_t, s_bot-ledge_t, s_bot); // ledge
                sbox(x, clip_w, Rc+T+ledge_play, Rc+T+ledge_play+lip_t, s_bot-ledge_t, s_bot+lip_h); // lip
            }
            sbox(xm, clip_span, Rc-leg_t, Rc, rail_s-rail_h/2, rail_s+rail_h/2);        // rail
            // anti-rotation tab: root under the clip, then sideways under the standoff
            zt = min(-standoff_h/2 - tab_gap, -bar_d/2 - 1);    // never into the bar
            translate([x1-clip_w/2, -4, zt-tab_th]) cube([clip_w, 8, max(tab_th, -Ri-1-(zt-tab_th))]); // web up into the clip
            translate([x1-clip_w/2, -tab_back, zt-tab_th]) cube([clip_w, tab_back+4, tab_th]);
            translate([x1, -tab_back, zt-tab_th]) cube([xs+tab_under-x1, tab_back-9, tab_th]);
        }
        xcyl((x0+x1)/2, 600, Ri);
        for (x=[x0,x1]) translate([x,0,0]) intersection() {
            sector(mouth_dir-mouth_ang/2, mouth_dir+mouth_ang/2, Rc+0.1);
            cube([clip_w+0.2, 100, 100], center=true);
        }
    }
}

module tablet() {
    color([0.15,0.35,0.8]) sbox(xm, W, Rc+0.01, Rc+T, s_bot+0.01, s_top);
    color([0.05,0.08,0.15]) sbox(xm, W-24, Rc+T, Rc+T+0.1, s_bot+12, s_top-12);
}
module bar()      color([0.8,0.8,0.82]) xcyl(0, standoff_cc+2*standoff_w+30, bar_d/2);
module standoffs() for (m=[-1,1]) color([0.45,0.45,0.48,0.6])
    translate([m*(xs+standoff_w/2)-standoff_w/2, -glass_y, -standoff_h/2]) cube([standoff_w, glass_y, standoff_h]);
module glass()    color([0.55,0.8,0.85,0.35]) translate([-270, -glass_y-4, -110]) cube([540, 4, 240]);

module front_frame() mirror([0,1,0]) children();
front_frame() {
    if (part=="holder") holder();
    if (part=="context") { tablet(); bar(); standoffs(); glass(); }
    if (part=="clash") intersection() { holder(); union() { tablet(); bar(); standoffs(); glass(); } }
    if (part=="scene") { color([0.95,0.45,0.1]) holder(); tablet(); bar(); standoffs(); glass(); }
    if (part=="side")  { color([0.95,0.45,0.1]) holder(); tablet(); bar(); standoffs(); glass(); }
    if (part=="rear")  { color([0.95,0.45,0.1]) holder(); bar(); standoffs(); }
}
