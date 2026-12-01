# L1 -- input-matching series inductor, target 40 pH

Role in schematic: series element in the RF signal path between the input
DC-block (C1/C2 node) and the base of the common-emitter transistor
(npn13G4). Confirmed from the LNA schematic photo earlier in this project.

Structure: single-turn square loop (planar spiral with n=1), sized via the
Mohan/modified-Wheeler formula. At w=4 um trace width, solves to
**d_out ≈ 24.80 um** outer dimension (computed by `spiral_geometry.py` at
runtime -- this number will shift slightly if you change `W` in the CONFIG
blocks).

## Run order

```bash
cd /foss/designs/L1
python3 klayout_gds.py    # -> L1.gds
python3 openems_sim.py    # -> L1_sim/L1.s2p, L1_sim/L1_inductance.png
```

## Before trusting the result

1. Set the real `TOP_METAL_LAYER` GDS layer/datatype in `klayout_gds.py`
   (currently a placeholder).
2. Set the real substrate/metal stack numbers in `openems_sim.py` (currently
   placeholders, same as discussed for the earlier L1 T-line attempt).
3. Check the printed "Extracted L at 130 GHz" against the 40 pH target --
   tune `W` if it's off.
4. Import the resulting `L1_sim/L1.s2p` into Qucs-S as an S2P block in place
   of the ideal L1 element, per the co-simulation steps discussed earlier.
