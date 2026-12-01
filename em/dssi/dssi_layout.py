import gdstk
import numpy as np

TM2 = (126, 0)
TM1 = (125, 0)
TV1 = (134, 0)
M5  = (67,  0)
GND = (8,   0)

w       = 10.0
g       = 4.0
pitch   = w + g
r_inner = 20.0
n       = 3.5
turns   = int(n)

lib  = gdstk.Library()
cell = lib.new_cell("DSSI")

def add_spiral(cell, layer):
    for i in range(turns):
        s = r_inner + i * pitch
        cell.add(gdstk.rectangle((-s-w, -s-w), ( s,   -s),    layer=layer[0], datatype=layer[1]))
        cell.add(gdstk.rectangle(( s,   -s-w), ( s+w,  s+w),  layer=layer[0], datatype=layer[1]))
        cell.add(gdstk.rectangle((-s-w,  s),   ( s+w,  s+w),  layer=layer[0], datatype=layer[1]))
        cell.add(gdstk.rectangle((-s-w, -s+pitch), (-s, s+w), layer=layer[0], datatype=layer[1]))
    s = r_inner + turns * pitch
    cell.add(gdstk.rectangle((-s-w, -s-w), (s, -s), layer=layer[0], datatype=layer[1]))
    cell.add(gdstk.rectangle((s, -s-w), (s+w, 0),   layer=layer[0], datatype=layer[1]))

add_spiral(cell, TM2)
add_spiral(cell, TM1)

outer = r_inner + turns * pitch + w

cell.add(gdstk.rectangle((-outer-30, -w/2), (-outer, w/2), layer=TM2[0], datatype=TM2[1]))
cell.add(gdstk.rectangle((-outer-30, -w/2), (-outer, w/2), layer=TM1[0], datatype=TM1[1]))
cell.add(gdstk.rectangle(( outer,    -w/2), ( outer+30, w/2), layer=TM2[0], datatype=TM2[1]))
cell.add(gdstk.rectangle(( outer,    -w/2), ( outer+30, w/2), layer=TM1[0], datatype=TM1[1]))

via_p = 4.0
for vx in np.arange(-outer-28, -outer-2, via_p):
    for vy in np.arange(-w/2+1, w/2-1, via_p):
        cell.add(gdstk.rectangle((vx, vy), (vx+2, vy+2), layer=TV1[0], datatype=TV1[1]))
for vx in np.arange(outer+2, outer+28, via_p):
    for vy in np.arange(-w/2+1, w/2-1, via_p):
        cell.add(gdstk.rectangle((vx, vy), (vx+2, vy+2), layer=TV1[0], datatype=TV1[1]))

cell.add(gdstk.rectangle((-w/2, -outer-20), (w/2, -r_inner), layer=M5[0], datatype=M5[1]))

gnd_m = 20
cell.add(gdstk.rectangle((-outer-gnd_m, -outer-gnd_m), (outer+gnd_m, outer+gnd_m), layer=GND[0], datatype=GND[1]))

out = "/foss/designs/dssi_inductor.gds"
lib.write_gds(out)
print("Done:", out)
print(f"Outer size: ~{2*outer:.0f} x {2*outer:.0f} um")
