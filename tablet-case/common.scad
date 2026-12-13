// Shared parameters and modules for the tablet case concepts (DRAFT).
// Case frame: X = along the long edge (0..W), Y = up in oven mode (0..H),
// Z = 0 at the outer back face, +Z toward the screen. Back features are at Z<0.

$fn = 48;

// ---- Tablet: Lenovo Tab TB311FU (PSREF). CONFIRM all with calipers ----
tab_w      = 235.7;   // long edge
tab_h      = 154.5;   // short edge
tab_t      = 7.5;     // body thickness
tab_bump_t = 9.4;     // thickness at camera bump (position unknown)
tab_r      = 10;      // corner radius (GUESS)
tab_mass   = 450;     // g (425-480)

// ---- Case shell ----
clr         = 0.5;    // in-plane clearance per side
clr_t       = 0.4;    // thickness clearance
wall        = 2.0;
back_t      = 2.0;
lip_t       = 1.6;    // front lip thickness
lip_w       = 3.5;    // front lip overlap onto the screen bezel
corner_keep = 30;     // left short edge: wall kept this far from each corner
catch_dx    = 4;      // right (insertion) end: how far the wall follows the corner curve (snap catch)
long_win    = [[-50, 60], [50, 60]];  // [centre offset from middle, length] windows in BOTH long edges (buttons/mic/microSD)
rim_top     = 14;     // back rim widths along the long edges
rim_bot     = 20;
back_corner_open = 35;  // back left open this far from each short edge (camera)
spine_w     = 30;     // back strip under each hook
hook_dx     = 70;     // hook spacing: +-hook_dx from the middle
pad_dx      = 30;     // glass stand-off pads on the bottom rim: +-pad_dx from the middle
pad_w       = 14;
pad_y       = [12, 19];

// ---- Oven (photo measurements; CONFIRM) ----
bar_d      = 16.3;    // +-0.8
bar_gap    = 29;      // clear between bar back and glass, +-1.5
bar_above  = 29;      // free space above the bar
bar_len    = 430;     // between end brackets
g_b        = 12;      // case top edge to bar bottom when hanging

// ---- Hook ----
hook_ri    = 9.5;     // inner radius (bar max 17.1 dia fits; play 1.35 mm)
hook_t     = 5;       // hook wall
lip_ang    = 135;     // C ends this many degrees from the top, on the front side (mouth opens down-back)

// ---- Stand ----
view_angle = 65;      // screen angle from the table

// ---- Printer ----
bed        = [260, 260];
bed_margin = 5;

// ---- Derived ----
W     = tab_w + 2*clr + 2*wall;
H     = tab_h + 2*clr + 2*wall;
D     = back_t + tab_t + clr_t + lip_t;
r_out = tab_r + clr + wall;
r_cav = tab_r + clr;
Rb    = bar_d/2;
Ro    = hook_ri + hook_t;
theta = 90 - view_angle;   // back tilt from vertical
spines = [W/2 - hook_dx, W/2 + hook_dx];

assert(W + 2*bed_margin <= bed[0] && H + 2*bed_margin <= bed[1], "case does not fit the bed");
assert(2*hook_ri*sin((360 - 90 - lip_ang)/2) > bar_d + 0.8, "hook mouth narrower than bar max");

module rrect(w, h, r) {
    translate([r, r]) offset(r = r) square([w - 2*r, h - 2*r]);
}

module arc2d(r1, r2, a0, a1) {
    intersection() {
        difference() { circle(r2); circle(r1); }
        polygon(concat([[0, 0]], [for (a = [a0:5:a1]) 3*r2*[cos(a), sin(a)]], [3*r2*[cos(a1), sin(a1)]]));
    }
}

// Hook head in a 2D frame: x = up (oven), y = forward (+Z).
// Leg: x in [leg_x0, x_hc+Ro], y in [y_back, y_front]; hook centre (x_hc, y_hc).
module hook_head2d(x_hc, y_hc, leg_x0, y_back, y_front) {
    difference() {
        union() {
            translate([leg_x0, y_back]) square([x_hc + Ro - leg_x0, y_front - y_back]);
            hull() {
                translate([x_hc - Ro/2, y_back]) square([Ro*1.5, y_front - y_back]);
                translate([x_hc, y_hc]) intersection() { circle(Ro); translate([0, -Ro]) square([Ro, 2*Ro]); }
            }
            translate([x_hc, y_hc]) arc2d(hook_ri, Ro, -90, lip_ang);
            translate([x_hc, y_hc]) rotate(lip_ang) translate([hook_ri + hook_t/2, 0]) circle(d = hook_t);
        }
        translate([x_hc, y_hc]) circle(hook_ri);
    }
}

// Map a 2D (x=up, y=forward) profile extruded by w into case frame (Y, Z), centred on X=0.
module yz_extrude(w) {
    multmatrix([[0, 0, 1, -w/2], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
        linear_extrude(w) children();
}

module case_base(G) {
    difference() {
        union() {
            difference() {
                linear_extrude(D) rrect(W, H, r_out);
                translate([wall, wall, back_t]) linear_extrude(D) rrect(W - 2*wall, H - 2*wall, r_cav);
            }
            translate([0, 0, D - lip_t]) linear_extrude(lip_t) difference() {
                rrect(W, H, r_out);
                translate([wall + clr + lip_w, wall + clr + lip_w])
                    rrect(W - 2*(wall + clr + lip_w), H - 2*(wall + clr + lip_w), max(1, tab_r - lip_w));
            }
            for (s = [-1, 1]) translate([W/2 + s*pad_dx - pad_w/2, pad_y[0], -G]) cube([pad_w, pad_y[1] - pad_y[0], G + 0.01]);
        }
        translate([0, 0, -1]) linear_extrude(back_t + 1.01) difference() {
            translate([wall, wall]) rrect(W - 2*wall, H - 2*wall, r_cav);
            translate([back_corner_open, H - rim_top]) square([W - 2*back_corner_open, rim_top]);
            translate([back_corner_open, 0]) square([W - 2*back_corner_open, rim_bot]);
            for (x = spines) translate([x - spine_w/2, 0]) square([spine_w, H]);
        }
        translate([-1, corner_keep, -1]) cube([wall + clr + lip_w + 1, H - 2*corner_keep, D + 2]);
        translate([W - wall - r_cav + catch_dx, -1, -1]) cube([50, H + 2, D + 2]);
        for (wn = long_win) {
            translate([W/2 + wn[0] - wn[1]/2, -1, back_t]) cube([wn[1], wall + clr + lip_w + 1, D]);
            translate([W/2 + wn[0] - wn[1]/2, H - wall - clr - lip_w, back_t]) cube([wn[1], wall + clr + lip_w + 1, D]);
        }
    }
}

module tablet() {
    translate([wall + clr, wall + clr, back_t + clr_t/2]) {
        color([0.25, 0.25, 0.28]) linear_extrude(tab_t - 0.3) rrect(tab_w, tab_h, tab_r);
        color([0.05, 0.08, 0.15]) translate([0, 0, tab_t - 0.3]) linear_extrude(0.3) rrect(tab_w, tab_h, tab_r);
        color([0.2, 0.45, 0.8]) translate([12, 12, tab_t]) linear_extrude(0.05) square([tab_w - 24, tab_h - 24]);
    }
}

// Oven scene in case frame. G = how far the glass is behind the case back.
module oven_env(G) {
    color([0.6, 0.75, 0.8, 0.55]) translate([W/2 - 300, -120, -G - 3]) cube([600, H + 220, 3]);
    color([0.75, 0.75, 0.78]) translate([W/2 - bar_len/2, H + g_b + Rb, -G + bar_gap + Rb])
        rotate([0, 90, 0]) cylinder(d = bar_d, h = bar_len, $fn = 64);
    color([0.6, 0.6, 0.62]) for (s = [-1, 1])
        translate([W/2 + s*(bar_len/2 + 8) - 8, H + g_b + Rb - 8, -G]) cube([16, 16, bar_gap + Rb]);
}

module table_env() {
    color([0.72, 0.6, 0.45]) translate([-200, -200, -3]) cube([600, 400, 3]);
}

module bed_env() {
    color([0.2, 0.2, 0.2]) translate([0, 0, -1.5]) cube([bed[0], bed[1], 1]);
}
