# Touchstone generation pipeline — 130 GHz cascode LNA (IHP SG13G2)

Component-wise KLayout + openEMS pipeline to self-design and EM-characterize
the LNA's passives, producing Touchstone (.s2p) files for Qucs-S co-simulation
— the same methodology the reference paper (Simone et al., APMC 2025) used
for their output transformer.

## Scope: which components actually get this treatment, and which don't

This is the important part, read before running anything.

The reference paper's own Section III explicitly states: *"All active and
passive components, including transistors, resistors, and capacitors, are
instantiated using PDK elements from the SG13G2 process."* Only the
differential output **transformer** got the full custom KLayout-draw +
openEMS-FDTD + Touchstone treatment — everything else (L1–L4, R1–R3, C1–C6)
was a plain PDK model instance at the schematic level.

Applying that same logic here, component by component:

| Component | Value(s) | Treatment | Folder |
|---|---|---|---|
| L1 | 40 pH | Custom EM design (no adequate PDK primitive at this value/frequency) | `L1/` |
| L2 | 100 pH | Custom EM design | `L2/` |
| L4 | 107 pH | Custom EM design | `L4/` |
| L3 | 10 nH | **Excluded** — it's a bias RF choke, not an RF-path matching element; see `L3_RFC_note/README.md` | `L3_RFC_note/` |
| R1, R2, R3 | 2.5k / 3k / 13k Ω | **Excluded** — already using validated PDK compact models (`rhigh`) with real fab-calibrated `cornerRES.lib` sheet resistance; a hand-built openEMS resistor model would be *less* accurate than the PDK's own model, not more | `resistors_and_capacitors/` |
| C1–C6 | 300/38/72/44/200/31 fF | **Excluded** — same reasoning, using PDK `cap_rfcmim` + `cornerCAP.lib` | `resistors_and_capacitors/` |

So only **L1, L2, L4** get a self-contained klayout_gds.py + openems_sim.py
pair. Re-deriving R1–R3/C1–C6 from scratch in openEMS would duplicate work
the PDK's own device models already do more accurately (they're calibrated
against real process data; a generic openEMS box model isn't). If you have a
specific reason to want one of them EM-characterized anyway (e.g. verifying
the PDK model itself), say so and I'll build that separately — it's a
different kind of exercise (validating an existing model) than what this
pipeline does (designing a component that has no existing model).

## Structure

```
L1/spiral_geometry.py   -- shared sizing (Mohan/modified-Wheeler formula) + geometry generator
L1/klayout_gds.py       -- builds the loop geometry, writes L1.gds for KLayout inspection/DRC
L1/openems_sim.py       -- builds the SAME geometry in CSXCAD, runs openEMS FDTD, writes L1.s2p
L1/README.md            -- component-specific notes

L2/ ... (same 4 files, target = 100 pH)
L4/ ... (same 4 files, target = 107 pH)

L3_RFC_note/README.md              -- why L3 is out of scope
resistors_and_capacitors/README.md -- R1-R3, C1-C6 dimensions (already computed) + why no EM step needed
```

## Before running anything

Every `openems_sim.py` has a CONFIG block with placeholder substrate/metal
values (`substrate_epsR`, `substrate_thickness`, `metal_thickness`). These
are NOT your real SG13G2 stack numbers — pull the actual values from
`/foss/pdks/ihp-sg13g2/` (same source your DSSI script used) before trusting
the results.

Every `klayout_gds.py` has a placeholder `TOP_METAL_LAYER = (134, 0)` GDS
layer/datatype tuple. Verify this against KLayout's own Layers panel
(View > Layers) or the `sg13g2.lyp`/`.map` file before running — don't trust
the placeholder number, I could not independently confirm it against your
exact PDK revision.

## Run order, per component (e.g. L1)

```bash
cd /foss/designs/L1
python3 klayout_gds.py      # writes L1.gds -- open in KLayout, sanity-check the shape, run DRC
python3 openems_sim.py      # runs the FDTD solve, writes L1_sim/L1.s2p and a L vs freq plot
```

Then in Qucs-S: swap the ideal L1/L2/L4 elements for S2P Touchstone blocks
pointing at the corresponding `.s2p` file, same procedure discussed earlier
in this conversation for L1.

## Known limitations (carried over from earlier discussion)

- The Mohan formula sizing is a starting point, not exact — `python3
  openems_sim.py` prints the extracted L at 130 GHz; if it's off target,
  adjust `W` (primary knob) in that file's CONFIG block and re-run.
- These are single-turn square loops. That's sized correctly for 40–107 pH;
  it would NOT be an appropriate structure for something in the nH range
  (see the L3 note) — don't reuse this pipeline unmodified for larger values.
- Per the paper's own findings (2.7 pH / 0.4 pH residual port parasitics on
  their transformer), check your extracted L vs. frequency for a similar
  small constant offset from target — the `AddMSLPort` `MeasPlaneShift`
  de-embedding should minimize this, but verify rather than assume.
