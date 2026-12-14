/* [Plate] */
// Plate length
plate_l = 120;
// Plate width
plate_w = 80;
// Plate thickness
plate_t = 8;

/* [Hole] */
// Hole diameter
hole_d = 8;
// Hole distance from each edge
hole_inset = 15;

/* [Hidden] */
$fn = 64;

difference() {
    cube([plate_l, plate_w, plate_t]);
    translate([hole_inset, hole_inset, -1]) cylinder(d = hole_d, h = plate_t + 2);
}
