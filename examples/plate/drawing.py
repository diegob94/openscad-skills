"""Run with: scaddraw drawing.py   (optionally -D plate_l=180 -D hole_inset=20)"""
from scaddraw import Model, View, Sheet

part = Model("plate.scad")
p = part.params
L, W, T = p["plate_l"], p["plate_w"], p["plate_t"]
d, i = p["hole_d"], p["hole_inset"]

front = View(part, "front")
top = View(part, "top")
right = View(part, "right")

top.dim_h((0, 0), (L, 0), side="top", var="plate_l")
top.dim_v((0, 0), (0, W), var="plate_w")
top.dim_h((0, 0), (i, i), var="hole_inset")
top.dim_v((0, 0), (i, i), side="right", var="hole_inset")
top.diameter((i, i), d, note="THRU", var="hole_d")
front.dim_v((0, 0), (0, T), var="plate_t")
front.centerline((i, -3), (i, T + 3))

sheet = Sheet("A4", title="Plate", notes=["All dimensions in mm."])
sheet.arrange(front, top=top, side=right)
sheet.save("plate_drawing")
sheet.save("plate_params", params=True)
