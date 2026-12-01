# L2 -- input-matching shunt inductor, target 100 pH

Role in schematic: shunt element (to ground) at the base node of the
common-emitter transistor (npn13G4), part of the input L-match together with
L1. Confirmed from the LNA schematic photo earlier in this project.

Structure: single-turn square loop (planar spiral with n=1), sized via the
Mohan/modified-Wheeler formula. At w=4 um trace width, solves to
**d_out ≈ 46.76 um** outer dimension (computed by `spiral_geometry.py` at
runtime).

## Run order

```bash
cd /foss/designs/L2
python3 klayout_gds.py    # -> L2.gds
python3 openems_sim.py    # -> L2_sim/L2.s2p, L2_sim/L2_inductance.png
```

## Important: L2 is a SHUNT element, not series like L1/L4

This script builds and simulates it the same way as L1/L4 (2-port, series
extraction formula `Zs = 2*Z0*S11/(1-S11)`), which gives you a valid 2-port
Touchstone file either way. But when you wire it into Qucs-S, remember L2's
actual circuit role is one terminal to the RF node, the other to ground --
so when importing the S2P block, tie port 2 to ground rather than treating
it as an inline series path like L1/L4. If you'd rather extract it as a true
1-port shunt structure (port 2 replaced by a direct via-to-ground in the EM
model itself, using `Zin = Z0*(1+S11)/(1-S11)` like your DSSI script), that's
a valid alternative approach -- say so and I'll adapt the script.

## Before trusting the result

1. Set the real `TOP_METAL_LAYER` GDS layer/datatype in `klayout_gds.py`.
2. Set the real substrate/metal stack numbers in `openems_sim.py`.
3. Check the printed "Extracted L at 130 GHz" against the 100 pH target --
   tune `W` if it's off.
4. Import the resulting `L2_sim/L2.s2p` into Qucs-S in place of the ideal L2
   element (mind the shunt-vs-series wiring note above).
