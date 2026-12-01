# L3 -- collector RF choke, 10 nH -- why it's not in this pipeline

From the LNA schematic photo: L3 sits between the top VCC/bias rail and the
L4/C6 output path, feeding the collector of the cascode transistor (npn13G1).
It's a **bias-path RF choke**, not an RF-signal-path matching element like
L1/L2/L4.

## Why the single-turn square-loop pipeline (used for L1/L2/L4) doesn't apply here

The `spiral_geometry.py` sizing in the sibling folders assumes a single turn
(n=1). Run the sizing formula for 10 nH at the same w=4 um trace width used
for L1/L2/L4, and it doesn't converge to anything physically sane at n=1 --
you'd need either a huge single loop or, more realistically, a multi-turn
spiral. A literal on-chip inductor at 10 nH, 130 GHz is almost certain to
self-resonate well below your operating band (parasitic turn-to-turn and
turn-to-substrate capacitance scale with the area a 10 nH spiral would need),
so even if drawn, it would not behave as a 10 nH element at 130 GHz.

## What a choke actually needs

L3's only job is presenting high impedance at 130 GHz to block RF from
leaking into the DC supply -- it does not need to hold a specific, accurate
L value across a broadband sweep the way a matching-network element does.
Practically, this is usually realized as:

- A high-impedance quarter-wave (or odd-multiple) transmission line stub at
  the operating frequency, rather than a literal wound inductor, or
- A genuine multi-turn spiral, accepted to be operating well past its
  self-resonant frequency (deliberately, since a self-resonant/near-open
  structure is exactly what gives a good RF choke).

Both of those are a different design exercise from "hit this L value across
a 110-170 GHz Touchstone sweep," which is what the L1/L2/L4 scripts do.

## Recommendation

Leave L3 as an ideal (or near-ideal) element in Qucs-S -- consistent with
how the reference paper treated it (no custom EM design for any of L1-L4).
If you specifically want a physical choke design verified in openEMS, that's
a legitimate but separate task (size a high-Z T-line stub or multi-turn
spiral for adequate impedance at 130 GHz, not for a target L value) -- flag
that explicitly and it can be built as its own script, not a variant of the
L1/L2/L4 template.
