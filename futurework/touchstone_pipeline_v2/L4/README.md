# L4 -- output-matching series inductor, target 107 pH

Role in schematic: series element between the collector node (output of the
cascode transistor npn13G1) and the DC-block capacitor C6, feeding the 50 Ω
output port P2. Confirmed from the LNA schematic photo earlier in this
project.

Structure: single-turn square loop (planar spiral with n=1), sized via the
Mohan/modified-Wheeler formula. At w=4 um trace width, solves to
**d_out ≈ 49.24 um** outer dimension (computed by `spiral_geometry.py` at
runtime).

## Run order

```bash
cd /foss/designs/L4
python3 klayout_gds.py    # -> L4.gds
python3 openems_sim.py    # -> L4_sim/L4.s2p, L4_sim/L4_inductance.png
```

## Before trusting the result

1. Set the real `TOP_METAL_LAYER` GDS layer/datatype in `klayout_gds.py`.
2. Set the real substrate/metal stack numbers in `openems_sim.py`.
3. Check the printed "Extracted L at 130 GHz" against the 107 pH target --
   tune `W` if it's off.
4. Import the resulting `L4_sim/L4.s2p` into Qucs-S as an S2P block in place
   of the ideal L4 element, per the co-simulation steps discussed earlier.
   L4 is a series (through) element like L1, so no shunt-vs-series wiring
   caveat here (unlike L2).
