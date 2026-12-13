// Concept A: two swing arms on M4 pivots near the case top.
// Oven: arms point up behind the case, hooks over the bar.
// Stand: case upside down (screen auto-rotates), arms swing back ~psi_s until they hit a printed stop;
// the hook heads are the feet.
include <common.scad>

part = "oven";   // oven | stand | plate | case | arm | stand_parts | stand_tablet

e        = 25;    // pivot distance below the case top edge
arm_a    = 10;    // arm thickness (Z when folded)
arm_wid  = 12;    // arm width (X)
arm_clr  = 0.6;   // arm to back-plate gap
side_clr = 0.4;   // arm to cheek gap
cheek_t  = 4;
pin_d    = 4.4;   // M4 bolt, nyloc nut (friction)
cheek_l  = 7;     // cheek half-length along Y

G   = arm_a + arm_clr;          // glass stand-off
u_p = H - e;
f_p = -arm_a/2 - arm_clr;
x_hc = e + g_b + hook_ri;                       // hook centre along the arm
y_hc = (-G + bar_gap + Rb) - f_p;               // hook centre across the arm
x_top = x_hc + Ro;

// ---- stand angle search: arm swing psi so the hook foot and the case edge both touch the table ----
function to_case(p, psi) = [u_p + p[0]*cos(psi) + p[1]*sin(psi), f_p - p[0]*sin(psi) + p[1]*cos(psi)];
function relz(c) = (H - c[0])*cos(theta) + c[1]*sin(theta);
arm_pts = concat(
    [for (a = [0:10:350]) arm_a/2*[cos(a), sin(a)]],
    [[x_top, -arm_a/2], [x_top, arm_a/2]],
    [for (a = [-90:3:lip_ang]) [x_hc, y_hc] + Ro*[cos(a), sin(a)]],
    [for (a = [0:15:345]) [x_hc, y_hc] + (hook_ri + hook_t/2)*[cos(lip_ang), sin(lip_ang)] + hook_t/2*[cos(a), sin(a)]]);
function minrel(psi) = min([for (p = arm_pts) relz(to_case(p, psi))]);
function bisect(lo, hi, n) = n == 0 ? (lo + hi)/2 :
    (minrel((lo + hi)/2) < 0 ? bisect((lo + hi)/2, hi, n - 1) : bisect(lo, (lo + hi)/2, n - 1));
psi_s = bisect(100, 180, 30);
echo(str("A: G=", G, " psi_stand=", psi_s, " minrel(100)=", minrel(100), " minrel(180)=", minrel(180)));

module arm2d() {
    difference() {
        union() {
            hull() { circle(d = arm_a); translate([x_top - 0.01, -arm_a/2]) square([0.01, arm_a]); }
            hook_head2d(x_hc, y_hc, x_hc - Ro, -arm_a/2, arm_a/2);
        }
        circle(d = pin_d);
    }
}

module arm_at(psi) {   // in case frame, one per spine via caller
    translate([0, u_p, f_p]) rotate([-psi, 0, 0]) yz_extrude(arm_wid) arm2d();
}

module teardrop_x(len, r) {
    hull() {
        rotate([0, 90, 0]) cylinder(r = r, h = len, center = true);
        translate([0, 0, -r*sqrt(2)]) cube([len, 0.01, 0.01], center = true);
    }
}

module clevis() {
    cw = arm_wid + 2*side_clr + 2*cheek_t;
    difference() {
        union() {
            for (s = [-1, 1]) translate([s*(arm_wid/2 + side_clr + cheek_t/2) - cheek_t/2, u_p - cheek_l, -G]) cube([cheek_t, 2*cheek_l, G + 0.01]);
            // stop block between and under the cheeks
            intersection() {
                translate([0, u_p, f_p]) multmatrix([[0, 0, 1, -cw/2], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]]) linear_extrude(cw)
                    intersection() {
                        rotate(-psi_s) translate([-40, -40]) square([80, 40 - arm_a/2]);
                        translate([-18, -40]) square([18, 80]);
                    }
                translate([-cw/2, u_p - 18, -G]) cube([cw, 18 + cheek_l, G + 0.01]);
            }
        }
        translate([0, u_p, f_p]) teardrop_x(cw + 2, pin_d/2);
    }
}

module case_a() {
    case_base(G);
    for (x = spines) translate([x, 0, 0]) clevis();
}

module arms_at(psi) { for (x = spines) translate([x, 0, 0]) arm_at(psi); }

module to_world_oven() { rotate([90, 0, 0]) children(); }
module to_world_stand() { rotate([-theta, 0, 0]) rotate([90, 0, 0]) translate([W, H, 0]) rotate([0, 0, 180]) children(); }

module print_case() { translate([0, 0, D]) rotate([180, 0, 0]) translate([0, -H, 0]) case_a(); }
module print_arm() { linear_extrude(arm_wid) arm2d(); }

if (part == "case") print_case();
if (part == "arm") print_arm();
if (part == "oven") to_world_oven() { color([0.95, 0.55, 0.15]) case_a(); color([0.2, 0.6, 0.9]) arms_at(0); tablet(); oven_env(G); }
if (part == "stand") { to_world_stand() { color([0.95, 0.55, 0.15]) case_a(); color([0.2, 0.6, 0.9]) arms_at(psi_s); tablet(); } table_env(); }
if (part == "stand_parts") to_world_stand() { case_a(); arms_at(psi_s); }
if (part == "stand_tablet") to_world_stand() translate([wall + clr, wall + clr, back_t + clr_t/2]) linear_extrude(tab_t) rrect(tab_w, tab_h, tab_r);
if (part == "plate") {
    bed_env();
    translate([(bed[0] - W)/2, bed[1] - H - bed_margin, 0]) color([0.95, 0.55, 0.15]) print_case();
    for (i = [0, 1]) translate([bed_margin + 10 + i*(x_top + 20), bed_margin + 10 + arm_a/2 + 2, 0]) color([0.2, 0.6, 0.9]) print_arm();
}
