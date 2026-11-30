import numpy as np
import gdstk
import os
from CSXCAD import ContinuousStructure
from openEMS import openEMS
from openEMS.physical_constants import C0

print("Setting up DSSI openEMS simulation...")

# ── Simulation directory ─────────────────────────────
sim_dir = "/foss/designs/dssi_sim"
os.makedirs(sim_dir, exist_ok=True)

# ── Layer Z-height mapping (SG13G2, µm) ─────────────
layer_z = {
    8:   (0.0,  0.5),
    67:  (3.0,  3.5),
    125: (7.0,  8.0),
    126: (9.0, 11.0),
    134: (8.0,  9.0),
}

# ── openEMS + CSXCAD objects ─────────────────────────
FDTD = openEMS(NrTS=50000, EndCriteria=1e-4)
FDTD.SetGaussExcite(f0=10e9, fc=9.9e9)
FDTD.SetBoundaryCond(['MUR','MUR','MUR','MUR','MUR','MUR'])

CSX = ContinuousStructure()
FDTD.SetCSX(CSX)

# ── Mesh ─────────────────────────────────────────────
mesh = CSX.GetGrid()
mesh.SetDeltaUnit(1e-6)

outer = 120
box   = outer + 50

mesh.AddLine('x', np.linspace(-box, box, 40).tolist())
mesh.AddLine('y', np.linspace(-box, box, 40).tolist())
mesh.AddLine('z', [-5, 0, 3, 3.5, 7, 8, 9, 11, 15])

# ── Substrate ────────────────────────────────────────
sub = CSX.AddMaterial('Substrate', epsilon=3.9, kappa=0.0)
sub.AddBox(priority=0, start=[-box,-box,-5], stop=[box,box,11])

# ── Metal materials ──────────────────────────────────
metal_names = {
    8:   'GND',
    67:  'Metal5',
    125: 'TopMetal1',
    126: 'TopMetal2',
    134: 'TopVia1',
}
metals = {k: CSX.AddMetal(v) for k,v in metal_names.items()}

# ── Import GDS polygons ──────────────────────────────
lib  = gdstk.read_gds("/foss/designs/dssi_inductor.gds")
cell = lib.cells[0]

for poly in cell.polygons:
    lnum = poly.layer
    if lnum not in layer_z:
        continue
    z0, z1 = layer_z[lnum]
    pts = poly.points
    x0, x1 = float(pts[:,0].min()), float(pts[:,0].max())
    y0, y1 = float(pts[:,1].min()), float(pts[:,1].max())
    metals[lnum].AddBox(
        priority=10,
        start=[x0, y0, z0],
        stop= [x1, y1, z1]
    )

print("GDS geometry loaded into CSXCAD")

# ── Ports (using FDTD.AddLumpedPort) ─────────────────
port1 = FDTD.AddLumpedPort(
    port_nr=1, R=50,
    start=[-outer-30, -5, 9],
    stop= [-outer,     5, 11],
    p_dir='z', excite=1.0
)

port2 = FDTD.AddLumpedPort(
    port_nr=2, R=50,
    start=[outer,    -5, 9],
    stop= [outer+30,  5, 11],
    p_dir='z', excite=0.0
)

# ── Save XML for AppCSXCAD visualization ─────────────
out_xml = "/foss/designs/dssi_openems.xml"
CSX.Write2XML(out_xml)
print(f"CSXCAD XML saved: {out_xml}")
print(f"\nVisualize 3D structure:")
print(f"  AppCSXCAD {out_xml} &")

# ── Run simulation ───────────────────────────────────
print("\nStarting FDTD simulation...")
FDTD.Run(sim_dir, cleanup=True, verbose=3)
print("Simulation complete! Results in:", sim_dir)
