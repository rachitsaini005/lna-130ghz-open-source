#!/usr/bin/env python3
"""
L2 -- KLayout GDS geometry generator (single-turn square-loop inductor, target 100 pH)
=========================================================================================

Self-contained script: computes the loop's outer dimension for the target
inductance (Mohan/modified-Wheeler formula, see spiral_geometry.py), builds
the geometry with gdstk, and writes a .gds file you can open directly in
KLayout for inspection / DRC / port labeling.

*** BEFORE RUNNING: set TOP_METAL_LAYER below to the correct SG13G2 GDS
    layer/datatype for your target metal (e.g. TopMetal2). Look this up in
    KLayout's Layers panel (View > Layers) or the sg13g2.lyp/.map file --
    don't trust the placeholder number below, verify it. ***

Run inside your iic-osic-tools container:
    cd /foss/designs/L2
    python3 klayout_gds.py

Requires: gdstk (pip install gdstk --break-system-packages if missing)
"""

import gdstk
from spiral_geometry import solve_dout_for_L, square_loop_segments, mohan_L

# ----------------------------------------------------------------------------
# CONFIG
# ----------------------------------------------------------------------------
COMPONENT_NAME = "L2"
TARGET_L = 100e-12          # Henries -- target inductance for this component (100 pH)
W = 4.0                      # um -- trace width
GAP = 6.0                    # um -- gap at the bottom of the loop (both ports live here)
PORT_LENGTH = 30.0           # um -- feed lead length for each port

TOP_METAL_LAYER = (134, 0)   # <-- FILL IN: (layer, datatype) for e.g. TopMetal2 -- VERIFY in KLayout
PORT_PIN_LAYER = (135, 0)    # <-- FILL IN: a pin/label layer for marking port locations

OUTPUT_GDS = f"{COMPONENT_NAME}.gds"

# ----------------------------------------------------------------------------
# Solve geometry
# ----------------------------------------------------------------------------
d_out = solve_dout_for_L(TARGET_L, W, n=1)
L_check = mohan_L(d_out, W, n=1)
print(f"{COMPONENT_NAME}: target={TARGET_L*1e12:.1f} pH -> d_out={d_out:.3f} um "
      f"(Mohan check: {L_check*1e12:.2f} pH), w={W} um, single turn")

segments = square_loop_segments(d_out, W, GAP, PORT_LENGTH)

# ----------------------------------------------------------------------------
# Build GDS
# ----------------------------------------------------------------------------
lib = gdstk.Library()
cell = lib.new_cell(COMPONENT_NAME)

for seg in segments:
    (x0, y0), (x1, y1) = seg['start'], seg['stop']
    rect = gdstk.rectangle((x0, y0), (x1, y1), layer=TOP_METAL_LAYER[0], datatype=TOP_METAL_LAYER[1])
    cell.add(rect)

# Port pin labels at the two feed ends (outer tips of feed1 / feed2)
half_out = d_out / 2.0
port1_xy = (-GAP / 2.0 - W / 2.0, -half_out - PORT_LENGTH)
port2_xy = (GAP / 2.0 + W / 2.0, -half_out - PORT_LENGTH)
cell.add(gdstk.Label("P1", port1_xy, layer=PORT_PIN_LAYER[0], texttype=PORT_PIN_LAYER[1]))
cell.add(gdstk.Label("P2", port2_xy, layer=PORT_PIN_LAYER[0], texttype=PORT_PIN_LAYER[1]))

lib.write_gds(OUTPUT_GDS)
print(f"GDS written to {OUTPUT_GDS} -- open in KLayout to inspect / run DRC / place ports.")
