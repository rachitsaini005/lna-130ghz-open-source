#!/usr/bin/env python3
"""
L4 -- CSXCAD/openEMS build + solve + Touchstone export (single-turn square-loop
inductor, target 107 pH)
=========================================================================================

Builds the same loop geometry as klayout_gds.py directly in CSXCAD (both are
generated from the shared spiral_geometry.py functions, so they stay
consistent), runs the openEMS FDTD solver, extracts the equivalent series
inductance vs frequency, and writes a Touchstone (.s2p) file for Qucs-S.

*** BEFORE RUNNING: fill in the CONFIG block below with YOUR actual SG13G2
    metal-stack numbers (substrate thickness/epsR, top-metal thickness) --
    these are placeholders. ***

Run inside your iic-osic-tools container:
    cd /foss/designs/L4
    python3 openems_sim.py

Requires: numpy, matplotlib (pylab), CSXCAD, openEMS python bindings.
"""

import os
import numpy as np
from pylab import figure, plot, xlabel, ylabel, title, grid, savefig

from CSXCAD import ContinuousStructure
from openEMS import openEMS

from spiral_geometry import solve_dout_for_L, square_loop_segments, mohan_L

# ----------------------------------------------------------------------------
# CONFIG
# ----------------------------------------------------------------------------
COMPONENT_NAME = "L4"
sim_path = os.path.join(os.getcwd(), f'{COMPONENT_NAME}_sim')
post_proc_only = False

f_start = 110e9                 # Hz (matches your SP1 sweep)
f_stop = 170e9                  # Hz
f0 = 130e9                      # Hz -- LNA operating frequency

TARGET_L = 107e-12              # Henries -- 107 pH
W = 4.0                          # um -- trace width (must match klayout_gds.py)
GAP = 6.0                        # um -- gap at bottom of loop (must match klayout_gds.py)
PORT_LENGTH = 30.0               # um -- feed lead length (must match klayout_gds.py)
port_impedance = 50.0            # Ohm

# --- Substrate: FILL IN with your actual SG13G2 dielectric stack values ---
substrate_epsR = 4.1
substrate_kappa = 1e-3
substrate_thickness = 5.0        # um -- FILL IN
substrate_cells = 4

metal_thickness = 2.0            # um -- FILL IN (top-metal thickness, e.g. TopMetal2)

margin_xy = 100.0
margin_z = 150.0
unit = 1e-6

# ----------------------------------------------------------------------------
# Solve geometry (same functions used by klayout_gds.py -- keep W/GAP/PORT_LENGTH
# identical between the two scripts so the simulated shape matches the GDS)
# ----------------------------------------------------------------------------
d_out = solve_dout_for_L(TARGET_L, W, n=1)
L_check = mohan_L(d_out, W, n=1)
print(f"{COMPONENT_NAME}: target={TARGET_L*1e12:.1f} pH -> d_out={d_out:.3f} um "
      f"(Mohan check: {L_check*1e12:.2f} pH)")
segments = square_loop_segments(d_out, W, GAP, PORT_LENGTH)
half_out = d_out / 2.0

# ----------------------------------------------------------------------------
# Setup FDTD + CSXCAD
# ----------------------------------------------------------------------------
FDTD = openEMS(EndCriteria=1e-5)
FDTD.SetGaussExcite((f_start + f_stop) / 2, (f_stop - f_start) / 2)
FDTD.SetBoundaryCond(['MUR', 'MUR', 'MUR', 'MUR', 'PML_8', 'MUR'])

CSX = ContinuousStructure()
FDTD.SetCSX(CSX)
mesh = CSX.GetGrid()
mesh.SetDeltaUnit(unit)

# Bounding box from all segment corners
xs, ys = [], []
for seg in segments:
    (x0, y0), (x1, y1) = seg['start'], seg['stop']
    xs += [x0, x1]
    ys += [y0, y1]
xmin, xmax = min(xs), max(xs)
ymin, ymax = min(ys), max(ys)

# ----------------------------------------------------------------------------
# Materials
# ----------------------------------------------------------------------------
substrate = CSX.AddMaterial('substrate', epsilon=substrate_epsR, kappa=substrate_kappa)
substrate.AddBox(
    priority=0,
    start=[xmin - margin_xy, ymin - margin_xy, 0],
    stop=[xmax + margin_xy, ymax + margin_xy, substrate_thickness]
)

gnd = CSX.AddMetal('ground')
gnd.AddBox(
    priority=10,
    start=[xmin - margin_xy, ymin - margin_xy, 0],
    stop=[xmax + margin_xy, ymax + margin_xy, 0]
)

# Loop trace: one box per segment, all at the same metal height
signal = CSX.AddMetal('trace')
z0 = substrate_thickness
z1 = substrate_thickness + metal_thickness
for seg in segments:
    (x0, y0), (x1, y1) = seg['start'], seg['stop']
    signal.AddBox(priority=10, start=[x0, y0, z0], stop=[x1, y1, z1])

# ----------------------------------------------------------------------------
# Mesh
# ----------------------------------------------------------------------------
mesh.AddLine('x', sorted(set(xs)) + [xmin - margin_xy, xmax + margin_xy])
mesh.SmoothMeshLines('x', 2)
mesh.AddLine('y', sorted(set(ys)) + [ymin - margin_xy, ymax + margin_xy])
mesh.SmoothMeshLines('y', 2)
mesh.AddLine('z', [0, substrate_thickness, z1, z1 + margin_z])
mesh.SmoothMeshLines('z', 2)

# ----------------------------------------------------------------------------
# Ports: both feed leads point in +y (from the outer tip up into the loop),
# so BOTH ports use prop_dir='y' -- they are parallel leads, not opposite
# ends of a straight line.
# ----------------------------------------------------------------------------
ports = [None, None]
ports[0] = FDTD.AddMSLPort(
    1, signal, mesh,
    start=[-GAP / 2.0 - W, -half_out - PORT_LENGTH, z1],
    stop=[-GAP / 2.0, -half_out, z1],
    prop_dir='y', excite=1, FeedShift=10, MeasPlaneShift=PORT_LENGTH
)
ports[1] = FDTD.AddMSLPort(
    2, signal, mesh,
    start=[GAP / 2.0, -half_out - PORT_LENGTH, z1],
    stop=[GAP / 2.0 + W, -half_out, z1],
    prop_dir='y', MeasPlaneShift=PORT_LENGTH
)

# ----------------------------------------------------------------------------
# Run
# ----------------------------------------------------------------------------
if not post_proc_only:
    if not os.path.exists(sim_path):
        os.mkdir(sim_path)
    CSX.Write2XML(os.path.join(sim_path, f'{COMPONENT_NAME}.xml'))
    FDTD.Run(sim_path, verbose=3, cleanup=True)

# ----------------------------------------------------------------------------
# Post-process: S-parameters, series impedance, extracted inductance, Touchstone
# ----------------------------------------------------------------------------
freq = np.linspace(f_start, f_stop, 401)
for p in ports:
    p.CalcPort(sim_path, freq, ref_impedance=port_impedance)

s11 = ports[0].uf_ref / ports[0].uf_inc
s21 = ports[1].uf_ref / ports[0].uf_inc

# Series-element extraction (L4 is a THROUGH/series 2-port, not a shunt 1-port
# -- do not reuse the Zin = Z0*(1+S11)/(1-S11) shunt formula here).
Z0 = port_impedance
Zs = 2 * Z0 * s11 / (1 - s11)          # equivalently: Zs = 2*Z0*(1-s21)/s21
omega = 2 * np.pi * freq
L_extracted = np.imag(Zs) / omega

f0_idx = np.argmin(np.abs(freq - f0))
print(f'Extracted L at {f0/1e9:.0f} GHz: {L_extracted[f0_idx]*1e12:.2f} pH '
      f'(target {TARGET_L*1e12:.0f} pH)')
print('If not close to target: adjust W in CONFIG (primary knob, re-solves d_out) or GAP, then re-run.')

# --- Touchstone (.s2p) export for Qucs-S ---
s12 = s21
s22 = s11
touchstone_path = os.path.join(sim_path, f'{COMPONENT_NAME}.s2p')
with open(touchstone_path, 'w') as f:
    f.write('# HZ S RI R 50\n')
    for i, fr in enumerate(freq):
        f.write(f'{fr} {s11[i].real} {s11[i].imag} {s21[i].real} {s21[i].imag} '
                f'{s12[i].real} {s12[i].imag} {s22[i].real} {s22[i].imag}\n')
print(f'Touchstone written to {touchstone_path} -- import as an S2P block in Qucs-S in place of ideal {COMPONENT_NAME}.')

# --- Plot extracted inductance vs frequency ---
figure()
plot(freq / 1e9, L_extracted * 1e12)
xlabel('frequency (GHz)')
ylabel('Extracted L (pH)')
title(f'{COMPONENT_NAME} -- extracted series inductance vs frequency')
grid()
savefig(os.path.join(sim_path, f'{COMPONENT_NAME}_inductance.png'))
print(f'Plot saved to {os.path.join(sim_path, f"{COMPONENT_NAME}_inductance.png")}')
