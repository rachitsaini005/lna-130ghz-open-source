# R1-R3, C1-C6 -- why there's no KLayout/openEMS/.snp step for these

Matching the reference paper's own methodology (Section III: *"All active
and passive components, including transistors, resistors, and capacitors,
are instantiated using PDK elements from the SG13G2 process"*), these use
validated PDK compact models directly in Qucs-S/Ngspice -- not custom EM
design. Building an openEMS geometry model for a 3 kΩ poly resistor or a
40 fF MIM cap would mean re-deriving, with an idealized box model, something
the PDK's own fab-calibrated compact model (`cornerRES.lib`, `cornerCAP.lib`)
already characterizes more accurately from real process data. No Touchstone
step is needed or appropriate here -- these stay as PDK PCells with SPICE
subcircuit models, same as the paper.

Dimensions were already computed earlier in this project; repeated here for
reference.

## Resistors -- `rhigh` PCell, R□ = 1360 Ω/sq

| Res | Target | Squares | W | L |
|---|---|---|---|---|
| R1 | 2.5 kΩ | 1.84 | 1 µm | 1.84 µm |
| R2 | 3 kΩ | 2.21 | 1 µm | 2.21 µm |
| R3 | 13 kΩ | 9.56 | 1 µm | 9.56 µm |

Netlist form: `R0 net1 net2 res_rhigh w=1u l=<L>u m=1`. Third PCell pin is a
substrate/well tie for the SD diffusion under the poly body -- tie to GND,
it is not a third circuit node.

Required ngspice library (already resolved during your Qucs-S debugging):
```
File=/foss/pdks/ihp-sg13g2/libs.tech/ngspice/models/cornerRES.lib
Section=res_typ
```

## Capacitors -- `cap_rfcmim` PCell, C' = 1.5 fF/µm² (+ small fringe term)

Square-plate sizing (W=L=s), from C(fF) ≈ 1.5·s² + 0.16·s:

| Cap | Target | Side (W=L) |
|---|---|---|
| C1 | 300 fF | 14.09 µm |
| C2 | 38 fF | 4.98 µm |
| C3 | 72 fF | 6.88 µm |
| C4 | 44 fF | 5.36 µm |
| C5 | 200 fF | 11.49 µm |
| C6 | 31 fF | 4.49 µm |

C2 and C6 are close to typical MIM cap minimum-plate-size DRC limits --
check that in KLayout before committing to layout.

Required ngspice library:
```
File=/foss/pdks/ihp-sg13g2/libs.tech/ngspice/models/cornerCAP.lib
Section=cap_typ
```

## If you actually want one of these EM-verified anyway

That's a legitimate, different exercise: validating an existing PDK model's
physical behavior (e.g. checking `cap_rfcmim`'s actual parasitic inductance
or substrate coupling at 130 GHz) rather than designing a component that has
no existing model. Say which specific device and why, and it can be built
as its own script -- it wouldn't reuse the L1/L2/L4 template, since the goal
and reference point (compact model vs. no model) are different.
