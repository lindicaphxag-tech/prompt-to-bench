// Bench clamp base plate, buildable with OpenSCAD built-ins only.
plate_l = 120;   // 0.1
plate_w = 80;    // 0.1
plate_t = 12;    // 0.1
hole_d = 6.6;    // 0.1
hole_inset = 15; // 0.1
hole_y = 40;     // 0.1
slot_w = 8;      // 0.1
slot_l = 40;     // 0.1
eps = 0.2;

difference() {
  cube([plate_l, plate_w, plate_t], center = false);
  for (x = [hole_inset, plate_l - hole_inset])
    translate([x, hole_y, -eps])
      cylinder(h = plate_t + 2*eps, d = hole_d, $fn = 48);
  translate([plate_l/2 - slot_l/2, plate_w/2 - slot_w/2, -eps])
    cube([slot_l, slot_w, plate_t + 2*eps]);
}
assert(hole_d < plate_w && slot_w < plate_w);
