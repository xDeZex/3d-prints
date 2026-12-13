// Concept B: two removable hook blades in dovetail rails on the case back. No hardware.
// Oven: blade slid down into the rail from the top edge, hook up and forward over the bar.
// Stand: blade flipped (turned over front-to-back) and slid up into the rail from the bottom end;
// the hook head behind the case is the foot. Case stays right way up.
include <common.scad>

part = "oven";   // oven | stand | plate | case | blade | stand_parts | stand_tablet

h_r    = 3;      // rail / groove depth
core_c = 4;      // blade core thickness
t_clr  = 0.2;    // dovetail clearance
bw     = 16;     // blade width
dv_m   = 8;      // groove mouth width
dv_ang = 30;     // locking flank angle (+X side); -X flank is 45 deg, print-friendly
rail_w = 3;      // rail wall outside the blade
L_eng  = 60;     // tongue engagement length
stop_l = 5;

G   = 2*h_r + core_c - t_clr;   // glass stand-off = blade back face
K_z = G + t_clr;
d1  = g_b + 2*hook_ri + hook_t;            // rail top end to head top (oven)
Y_hc = H + g_b + hook_ri;
Z_hc = -G + bar_gap + Rb;

// stand: head foot tangent to the table, case bottom-back edge on the table
f_c  = -t_clr - (bar_gap + Rb);
u_c  = (Ro - f_c*sin(theta))/cos(theta);
u_b  = u_c - Ro;
u_r0 = u_b + d1;                           // rail bottom end (stop rests here in stand mode)
K_y  = u_b + H + d1;
assert(u_r0 + L_eng <= H, "rail too short for stand engagement");
assert(H - L_eng >= u_r0, "rail too short for oven engagement");
echo(str("B: G=", G, " u_b=", u_b, " u_r0=", u_r0, " rail length=", H - u_r0));

module tongue2d() {
    polygon([[-dv_m/2 + t_clr, -h_r], [dv_m/2 - t_clr, -h_r],
             [dv_m/2 - t_clr + (h_r - t_clr)*tan(dv_ang), -t_clr], [-dv_m/2 + t_clr + (h_r - t_clr), -t_clr]]);
}
module xz_extrude(y0, len) { translate([0, y0, 0]) multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]) linear_extrude(len) children(); }

module blade() {   // oven pose, case frame, centred on X = 0
    translate([-bw/2, H - L_eng, -h_r - core_c]) cube([bw, L_eng + stop_l, core_c]);
    xz_extrude(H - L_eng, L_eng) tongue2d();
    translate([0, 0, -K_z]) mirror([0, 0, 1]) xz_extrude(H - L_eng, L_eng) tongue2d();
    translate([-bw/2, H, -G]) cube([bw, stop_l, G - t_clr]);
    yz_extrude(bw) hook_head2d(Y_hc, Z_hc, H + stop_l - 0.01, -G, -h_r);
}

module rails() {
    xz_extrude(u_r0, H - u_r0) {
        polygon([[-(bw/2 + rail_w), -h_r], [-dv_m/2, -h_r], [-dv_m/2 + h_r, 0.01], [-(bw/2 + rail_w), 0.01]]);
        polygon([[dv_m/2, -h_r], [bw/2 + rail_w, -h_r], [bw/2 + rail_w, 0.01], [dv_m/2 + h_r*tan(dv_ang), 0.01]]);
    }
}

module case_b() {
    case_base(G);
    for (x = spines) translate([x, 0, 0]) rails();
}

module blades_oven() { for (x = spines) translate([x, 0, 0]) blade(); }
module blades_stand() { for (x = spines) translate([x, K_y, -K_z]) rotate([180, 0, 0]) blade(); }

module to_world_oven() { rotate([90, 0, 0]) children(); }
module to_world_stand() { rotate([-theta, 0, 0]) rotate([90, 0, 0]) children(); }

module print_case() { translate([0, 0, D]) rotate([180, 0, 0]) translate([0, -H, 0]) case_b(); }
module print_blade() {
    translate([0, 0, bw/2]) multmatrix([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 0, 1]])
        translate([0, -(H - L_eng), G]) blade();
}

if (part == "case") print_case();
if (part == "blade") print_blade();
if (part == "oven") to_world_oven() { color([0.3, 0.75, 0.35]) case_b(); color([0.85, 0.25, 0.3]) blades_oven(); tablet(); oven_env(G); }
if (part == "stand") { to_world_stand() { color([0.3, 0.75, 0.35]) case_b(); color([0.85, 0.25, 0.3]) blades_stand(); tablet(); } table_env(); }
if (part == "stand_parts") to_world_stand() { case_b(); blades_stand(); }
if (part == "stand_tablet") to_world_stand() translate([wall + clr, wall + clr, back_t + clr_t/2]) linear_extrude(tab_t) rrect(tab_w, tab_h, tab_r);
if (part == "plate") {
    bed_env();
    translate([(bed[0] - W)/2, bed[1] - H - bed_margin, 0]) color([0.3, 0.75, 0.35]) print_case();
    for (i = [0, 1]) translate([bed_margin + 5 + i*(L_eng + d1 + stop_l + 15), bed_margin + 5, 0]) color([0.85, 0.25, 0.3]) print_blade();
}
