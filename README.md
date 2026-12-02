# Designing a 130 GHz Low-Noise Amplifier Using Open-Source Tools

An end-to-end, fully open-source design and characterization of a **130 GHz SiGe cascode LNA** on the **IHP SG13G2 130 nm BiCMOS open PDK**, using Qucs-S, Ngspice, KLayout and openEMS. The project reproduces and extends the flow validated by Simone *et al.* (APMC 2025), and ships a step-by-step **open-source toolchain tutorial** for setting the whole flow up on Apple Silicon (ARM64).

> **Context:** RISE-UP Summer 2026 research internship (ID: TID-2026-216), Dept. of Electrical Engineering, **IIT Jammu**.
> **Author:** Rachit Saini, B.E. Electrical Engineering, Thapar Institute of Engineering & Technology, Patiala ([ORCID 0009-0007-2861-1638](https://orcid.org/0009-0007-2861-1638))
> **Supervisor:** Dr. Alok Kumar Saxena, Assistant Professor, IIT Jammu

---

## Table of Contents

1. [Motivation](#1-motivation)
2. [Project Status](#2-project-status)
3. [Results](#3-results)
4. [Open-Source Toolchain & Tutorials (my contribution)](#4-open-source-toolchain--tutorials-my-contribution)
5. [Repository Structure](#5-repository-structure)
6. [Getting Started](#6-getting-started)
7. [Methodology](#7-methodology)
8. [Future Work](#8-future-work)
9. [Known Issues & Gotchas](#9-known-issues--gotchas)
10. [References & Acknowledgements](#10-references--acknowledgements)
11. [Citation](#11-citation)
12. [License](#12-license)

---

## 1. Motivation

Commercial RFIC flows (Cadence, Keysight ADS, CST, …) are expensive and gate-kept by licences, which is a real barrier for students and small labs. IHP's open **SG13G2** PDK (SiGe HBTs with f<sub>T</sub>/f<sub>max</sub> in the hundreds of GHz) makes sub-THz design possible with no licence cost, but the *tool flow* around it is poorly documented, especially on non-x86 hardware.

This project has two goals:

1. **Design:** reproduce the 130 GHz cascode LNA from the reference paper and push beyond it with EM characterization of additional passives.
2. **Enablement:** document the entire toolchain so that another student can reproduce it from scratch, including on an Apple-Silicon Mac.

### What is new relative to the reference paper

| | Simone *et al.* (APMC 2025) | This work |
|---|---|---|
| Circuit simulation (Qucs-S / Ngspice) | Yes | Yes (reproduced) |
| EM simulation of **output transformer** | Yes | n/a (reference only) |
| EM simulation of **input DSSI** (Differential Stacked Spiral Inductor) | No | **Yes, openEMS FDTD setup built (in progress, see §2)** |
| Component-wise EM pipeline for L1, L2, L4 | No | **Prototype scripts (see `futurework/`)** |
| Reproducible ARM64 / Apple-Silicon setup guide + video tutorials | No | **Yes (see §4)** |

---

## 2. Project Status

| Area | Status |
|---|---|
| Single-ended cascode LNA in Qucs-S / Ngspice (S-params, NF, stability, Gmax, P1dB) | ✅ Complete |
| DSSI layout generation (KLayout/gdstk → GDS) | ✅ Complete |
| DSSI openEMS FDTD simulation | ✅ Runs to completion |
| DSSI post-processing (L, Q extraction) | ⚠️ **In progress.** The committed `results/dssi_L.csv` and `dssi_Q.csv` are non-physical (negative L/Q) because of a sign-convention issue in how input impedance is derived from the port voltage/current. The planned fix is to compute `Zin = Z0·(1+S11)/(1−S11)` from the wave-decomposed S11. **Treat the current DSSI L/Q numbers as invalid.** |
| EM ↔ circuit co-simulation (Touchstone `.snp` → Qucs-S N-port block) | 🔜 Planned; DSSI port topology (2-port vs 4-port) must be settled first |
| Component-wise Touchstone pipeline (L1, L2, L4) | 🧪 Prototype, placeholder stack values still need replacing (see `futurework/`) |
| Cross-validation against a commercial EM solver | 💭 Optional, depends on departmental access (CST is x86-64 only and cannot run in the ARM64 container) |

---

## 3. Results

Single-ended cascode LNA simulated in Qucs-S/Ngspice with IHP SG13G2 `npn13G2` HBTs (110–170 GHz sweep):

| Metric | This work | Reference paper |
|---|---|---|
| S21 (gain) | ≈ 12.1 dB | 12.2 dB |
| S11 | ≈ −20.1 dB | −24.1 dB |
| S22 | ≈ −19.8 dB | n/a |
| Noise figure | ≈ 5.5 dB | n/a |
| Stability | Unconditionally stable, 110–170 GHz (μ, μ′ > 1) | n/a |

> The reference-paper column is taken from Simone *et al.*; the S11 gap (−20.1 vs −24.1 dB) is a matching-network difference I am still working to close. V<sub>CC</sub> is not stated in the paper; **2.2575 V** was adopted empirically.

Plots are in [`images/plots/`](images/plots): S11, S21, S22, noise figure, NFmin, stability factors, G<sub>max</sub> and inductor Q.

| Schematic (Qucs-S) | Layout (KLayout) | EM model (openEMS) |
|---|---|---|
| ![schematic](images/130%20GHz%20cascode%20LNA%20schematic%20in%20Qucs-S%20using%20IHP%20SG13G2%20npn13G2%20HBTs.png) | ![klayout](images/Klayout.png) | ![openems](images/open-ems-simulation.png) |

---

## 4. Open-Source Toolchain & Tutorials (my contribution)

A major deliverable of this project is **documentation and tutorials** that lower the barrier to entry for open-source RFIC design. They live in:

📂 **[`Open-Source_Toolchain-Workflow_Tutorial/`](Open-Source_Toolchain-Workflow_Tutorial)**

| Part | Topic |
|---|---|
| 1–8 | Linux and Qucs-S installation on a Macintosh (Apple Silicon): container setup, desktop access, Qucs-S, Ngspice and PDK configuration |
| 9 | KLayout and openEMS on Linux-on-Mac: layout generation and EM simulation |

Supporting written material:

- [`commands/`](commands): step-by-step command sheets (`IICLinux-Mac-Commands`, `LNA_Workflow_and_Commands`, `Install_Qucs-S_Ubuntu_26.04`, `Install_KLayout_Ubuntu_26.04`, `IHP_PDK_Setup_Commands`, `open_ems_simulation_English`).
- [`environment/SETUP.md`](environment/SETUP.md): environment summary and gotchas.
- [`spice/spiceinit.template`](spice/spiceinit.template): working `.spiceinit` template.

The toolchain overview diagram is at [`images/toolchain/Open-source-toolchain.png`](images/toolchain/Open-source-toolchain.png).

> The PDFs in [`tutorials/`](tutorials) are third-party/community reference material collected for convenience; they are not original to this repository. Credit belongs to their respective authors.

---

## 5. Repository Structure

```
.
├── schematics/                 Qucs-S schematics (lna.sch, lna-transient-analysis.sch)
├── spice/                      .spiceinit template for Ngspice + PDK models
├── em/dssi/                    Input DSSI: layout script, GDS, openEMS setup, post-processing, results
├── futurework/
│   └── touchstone_pipeline_v2/ Component-wise KLayout + openEMS → Touchstone pipeline (L1, L2, L4)
├── environment/SETUP.md        Container/tool environment notes
├── commands/                   Command sheets (install, PDK setup, workflow)
├── Open-Source_Toolchain-Workflow_Tutorial/   Video tutorial series (Parts 1–9)
├── tutorials/                  Third-party reference PDFs (Qucs-S, KLayout, …)
├── references/                 Papers underpinning this work
├── docs/                       Research poster, internship report, RISE-UP booklet
├── images/                     Schematic, layout, EM and plot figures
├── CITATION.cff
└── LICENSE
```

---

## 6. Getting Started

### Prerequisites

- Docker (Apple-Silicon Mac used for development; Linux/x86-64 also works)
- A browser (the container desktop is accessed over noVNC)

### Environment

| Item | Value |
|---|---|
| Container image | [`hpretl/iic-osic-tools`](https://github.com/iic-jku/IIC-OSIC-TOOLS) |
| Access | noVNC at `http://localhost/vnc.html` |
| Designs mount | `~/eda/designs` → `/foss/designs/` |
| PDK | IHP SG13G2 at `/foss/pdks/ihp-sg13g2/` |
| Circuit simulation | Qucs-S + Ngspice |
| Layout | KLayout (tech file `sg13g2.lyt`), `gdstk` |
| EM simulation | openEMS / CSXCAD (FDTD) |

Follow the video series and `commands/` sheets in order. Exact tool versions are still marked TODO in [`environment/SETUP.md`](environment/SETUP.md).

### Ngspice configuration

Copy [`spice/spiceinit.template`](spice/spiceinit.template) to `~/.spiceinit` and set your PDK model path. `set ngbehavior=hsa` is required.

### Run the circuit simulation

1. Copy `schematics/*.sch` into `/foss/designs/`.
2. Open `lna.sch` in Qucs-S, select Ngspice as the simulator.
3. Ensure the PDK libraries resolve (HBT: `cornerHBT.lib`, section `hbt_typ`; resistors: `cornerRES.lib`, `res_typ`; capacitors: `cornerCAP.lib`).
4. Run S-parameter, noise, stability and transient (P1dB) simulations.

### Run the DSSI EM simulation

```bash
cd /foss/designs
python3 em/dssi/dssi_layout.py            # generate GDS with gdstk
python3 em/dssi/dssi_to_openems.py        # build the CSXCAD model and run openEMS FDTD
python3 em/dssi/dssi_postprocess_final.py # post-process (see status note in §2)
```

---

## 7. Methodology

```
Qucs-S schematic ──► Ngspice (S-params, NF, stability, P1dB)
        │
        ▼
KLayout / gdstk ──► GDS of passives (DSSI, inductors)
        │
        ▼
openEMS (FDTD, SG13G2 stack) ──► S-parameters / Touchstone
        │
        ▼
Qucs-S N-port block replaces lumped passive ──► EM-aware LNA simulation
```

- **Active devices and R/C:** instantiated from PDK compact models (`npn13G*`, `rhigh`, `cap_rfcmim`), as in the reference paper.
- **Passives needing EM:** inductors/transformers with no adequate PDK primitive at this frequency are laid out and simulated in openEMS.
- **P1dB:** peak-to-peak output extraction over a 7-point P<sub>in</sub> sweep from −30 to 0 dBm.
- **Validation:** results are compared against the figures in the reference paper.

---

## 8. Future Work

- Fix DSSI post-processing and obtain valid L and Q.
- Decide 2-port vs 4-port DSSI topology, export broadband (110–170 GHz) Touchstone files, and close the EM co-simulation loop.
- Finish the L1/L2/L4 pipeline in [`futurework/touchstone_pipeline_v2`](futurework/touchstone_pipeline_v2) (replace placeholder substrate/metal stack and GDS layer values with real SG13G2 data).
- Treat L3 (10 nH bias choke) as a separate design problem (see its note); R1–R3 and C1–C6 remain PDK models by design.
- Topology refinement to match or beat the reference S11.

---

## 9. Known Issues & Gotchas

- Files not saved under `/foss/designs/` are **lost when the container restarts**.
- openEMS port files use underscore-number naming (`port_ut_1`, not `port_ut1`).
- openEMS output uses `%` as comment char: `np.loadtxt(fpath, comments='%')`.
- Ngspice `nf` / `nfmin` are already in dB; do not wrap in `dB()`.
- Key SG13G2 layers: TopMetal2 (126/0), TopMetal1 (125/0), TopVia1 (134/0), Metal5 (67/0), Metal1 (8/0).
- When writing Python in the container terminal, use heredocs (`cat > f.py << 'EOF'`); pasting into `nano` can corrupt indentation.
- ARM64 constraint: x86-only commercial tools (e.g. CST) cannot run in this flow.

---

## 10. References & Acknowledgements

### Base paper (primary reference)

[1] G. Simone, M. Grund, M. Koch, S. Breun, R. Weigel and N. Franchi, "Validation of an Open-Source RFIC Design Flow Using a 130 GHz Low-Noise Amplifier," *2025 Asia-Pacific Microwave Conference (APMC)*, 2025, doi: [10.1109/APMC65046.2025.11378430](https://doi.org/10.1109/APMC65046.2025.11378430).

### Reference PDK

[2] IHP GmbH, **IHP Open Source PDK** (SG13G2 130 nm SiGe BiCMOS): <https://github.com/IHP-GmbH/IHP-Open-PDK>. Released under Apache-2.0. Currently classified by IHP as *early access* for SG13G2. Documentation: <https://ihp-open-pdk-docs.readthedocs.io/en/latest/>.

### Related papers (in [`references/`](references))

[3] K. Herman *et al.*, "On the Versatility of the IHP BiCMOS Open Source and Manufacturable PDK," *IEEE Solid-State Circuits Magazine*, 2024, doi: [10.1109/MSSC.2024.3372907](https://doi.org/10.1109/MSSC.2024.3372907).

[4] K. Herman, R. Scholz and S. Andreev, "Reflections on the First European Open Source PDK by IHP – Experiences After One Year and Future Activities," *MIXDES*, 2024.

[5] M. Brinson and F. Salfelder, "Compact Device Modeling and Simulation with Qucs/Qucs-S/Xyce Modular Libraries," *28th Int. Conf. Mixed Design of Integrated Circuits and Systems (MIXDES)*, 2021.

[6] M. Chupilko, A. Kamkin *et al.*, "Survey of Open-source Flows for Digital Hardware Design," *2021 Ivannikov Memorial Workshop (IVMEM)*, doi: [10.1109/IVMEM53963.2021.00008](https://doi.org/10.1109/IVMEM53963.2021.00008).

[7] Schneider *et al.*, PAWR 2026, doi: [10.1109/PAWR69496.2026.11408537](https://doi.org/10.1109/PAWR69496.2026.11408537).

### Tools

[IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) · [Qucs-S](https://github.com/ra3xdh/qucs_s) · [Ngspice](https://ngspice.sourceforge.io/) · [KLayout](https://www.klayout.de/) · [openEMS](https://openems.de/) · [gdstk](https://github.com/heitzmann/gdstk)

### Acknowledgements

Thanks to Dr. Alok Kumar Saxena (IIT Jammu) for supervision, to the RISE-UP programme, and to IHP GmbH and the authors of the open-source tools above whose work makes this kind of project possible.

---

## 11. Citation

If you use this work, please cite it via [`CITATION.cff`](CITATION.cff), and also cite the base paper [1] and the IHP Open PDK [2].

```bibtex
@software{saini_lna130_2026,
  author  = {Saini, Rachit},
  title   = {Designing a 130 GHz Low Noise Amplifier using Open-Source Tools},
  year    = {2026},
  url     = {https://github.com/rachitsaini005/lna-130ghz-open-source}
}
```

---

## 12. License

Released under the [MIT License](LICENSE). Note that the IHP Open PDK (Apache-2.0) and the third-party papers/tutorial PDFs retain their own licences and copyrights.
