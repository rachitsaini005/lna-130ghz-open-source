# 130 GHz SiGe LNA using Open-Source Tools

Single-ended cascode LNA on the **IHP SG13G2 130 nm SiGe BiCMOS** PDK, designed and
characterised with an open-source flow (Qucs-S, Ngspice, openEMS, KLayout).

Developed during the **RISE-UP Summer 2026** research internship at
**IIT Jammu** (Dept. of Electrical Engineering), supervised by
**Dr. Alok Kumar Saxena**. Internship ID: TID-2026-216.

## Goal

Reproduce the open-source RFIC flow validation of Simone et al. (APMC 2025) and
extend it. **New contribution:** EM characterisation (openEMS, FDTD) of the
input Differential Stacked Spiral Inductor (DSSI); the reference paper only
EM-simulated the output transformer.

## Results

Circuit-level (Qucs-S / Ngspice), 110-170 GHz:

| Metric | This work | Simone et al. |
|---|---|---|
| S21 (dB) | ~12.1 | 12.2 |
| S11 (dB) | ~-20.1 | -24.1 |
| S22 (dB) | ~-19.8 | TODO |
| NF (dB) | ~5.5 | TODO |
| Stability | Unconditional (mu, mu') over 110-170 GHz | TODO |
| P1dB | TODO | TODO |

> Plots: see `results/plots/` (add S-parameter, NF, stability, P1dB figures).

## Status

- [x] Circuit simulation (S-params, NF/NFmin, stability, Gmax, P1dB)
- [x] openEMS FDTD run of the DSSI
- [ ] DSSI post-processing: L and Q extraction (sign-convention fix pending; do not rely on current L/Q numbers)
- [ ] DSSI port topology (2-port vs 4-port) to be finalised
- [ ] EM co-simulation: Touchstone (.snp) into Qucs-S N-port blocks
- [ ] Full layout GDS (DSSI, output transformer, LNA)

## Repository layout

```
docs/        poster, extended abstract, methodology notes
schematics/  Qucs-S schematics
spice/       Ngspice netlists, .spiceinit template
em/          openEMS scripts and Touchstone exports
layout/      KLayout / gdstk scripts and generated GDS
results/     plots and key metrics
environment/ tool versions and setup notes
```

## Reproducing

See [`environment/SETUP.md`](environment/SETUP.md) for the Docker setup and tool versions.

1. Start the `hpretl/iic-osic-tools` container and mount this repo at `/foss/designs/`.
2. Copy `spice/spiceinit.template` to `~/.spiceinit`.
3. Open the schematic in `schematics/` with Qucs-S and simulate, or run the netlists in `spice/` with Ngspice.
4. Run the EM flow in `em/dssi_openems/` (see its README).
5. Generate layout with the scripts in `layout/gds_scripts/`.

## Notes and assumptions

- VCC is not specified in the reference paper; 2.2575 V was adopted empirically.
- PDK models: `cornerHBT.lib`, section `hbt_typ`.
- Ngspice `nf` / `nfmin` outputs are already in dB.
- P1dB: peak-to-peak transient extraction over a 7-point Pin sweep, -30 to 0 dBm.
- The PDK is **not** included. Obtain it from the IHP-Open-PDK repository.
- EM tool is openEMS because the toolchain runs on ARM64; CST Studio Suite is x86-64 only.

## References

- Simone et al., APMC 2025 (primary reference).
- Herman et al., IEEE SSCM 2024, DOI 10.1109/MSSC.2024.3372907.
- Schneider et al., PAWR 2026, DOI 10.1109/PAWR69496.2026.11408537.

## License

MIT, see [LICENSE](LICENSE). The IHP SG13G2 PDK is under its own license.
