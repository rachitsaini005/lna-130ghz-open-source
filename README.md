# Designing a 130 GHz Low-Noise Amplifier Using Open-Source Tools

An end-to-end, fully open-source design and characterization of a **130 GHz SiGe cascode LNA** on the **IHP SG13G2 130 nm BiCMOS open PDK**, using Qucs-S, Ngspice, KLayout and openEMS. The project reproduces and extends the flow validated by Simone *et al.* (APMC 2025), and ships a step-by-step **open-source toolchain tutorial** for setting up the whole flow on Apple Silicon (ARM64).

> **Context:** Completed as part of the RISE-UP Summer 2026 research internship (ID: TID-2026-216), Dept. of Electrical Engineering, **IIT Jammu**.
> **Author:** Rachit Saini, B.E. Electrical Engineering, Thapar Institute of Engineering & Technology, Patiala ([ORCID 0009-0007-2861-1638](https://orcid.org/0009-0007-2861-1638))
> **Supervisor:** Dr. Alok Kumar Saxena, Assistant Professor, IIT Jammu

---

> **Known issue (DSSI EM work):** the DSSI layout and its openEMS results are **not valid**. See [`em/dssi/KNOWN_ISSUES.md`](em/dssi/KNOWN_ISSUES.md). This also applies to DSSI EM statements in the documents under `docs/`.

---

## Table of Contents

1. [Motivation](#1-motivation)
2. [Project Outcomes](#2-project-outcomes)
3. [Results](#3-results)
4. [Open-Source Toolchain & Tutorials](#4-open-source-toolchain--tutorials)
5. [Repository Structure](#5-repository-structure)
6. [Getting Started](#6-getting-started)
7. [Methodology](#7-methodology)
8. [Scope for Future Work](#8-scope-for-future-work)
9. [Notes & Gotchas](#9-notes--gotchas)
10. [References & Acknowledgements](#10-references--acknowledgements)
11. [Citation](#11-citation)
12. [License](#12-license)

---

## 1. Motivation

Commercial RFIC flows (Cadence, Keysight ADS, CST, …) are expensive and gated by licences, a real barrier for students and small labs. IHP's open **SG13G2** PDK (SiGe HBTs with f<sub>T</sub>/f<sub>max</sub> in the hundreds of GHz) makes sub-THz design possible at no licence cost, but the *tool flow* around it is sparsely documented, especially on non-x86 hardware.

This project had two goals:

1. **Design:** reproduce the 130 GHz cascode LNA from the reference paper and extend it with EM characterization of additional passives.
2. **Enablement:** document the entire toolchain so another student can reproduce it from scratch, including on an Apple-Silicon Mac.

### Contributions relative to the reference paper

| | Simone *et al.* (APMC 2025) | This work |
|---|---|---|
| Circuit simulation (Qucs-S / Ngspice) | Yes | Yes (reproduced) |
| EM simulation of **output transformer** | Yes | Reference only |
| EM simulation of **input DSSI** (Differential Stacked Spiral Inductor) | No | Attempted; layout is faulty, results not valid |
| Component-wise EM pipeline for L1, L2, L4 | No | **Yes: KLayout + openEMS → Touchstone scripts (`futurework/`)** |
| Reproducible ARM64 / Apple-Silicon setup guide + video tutorials | No | **Yes (see §4)** |

---

## 2. Project Outcomes

| Area | Outcome |
|---|---|
| Single-ended cascode LNA in Qucs-S / Ngspice (S-params, NF, stability, G<sub>max</sub>, P1dB) | ✅ Completed and characterized |
| DSSI layout generation (KLayout / gdstk → GDS) | ❌ Faulty (wrong layers, open winding) |
| DSSI openEMS FDTD simulation | ❌ Ran on the faulty layout; results not valid |
| Open-source toolchain documentation and 9-part video tutorial series | ✅ Completed |
| Component-wise Touchstone pipeline for L1, L2, L4 | ✅ Scripts developed; calibration against the real SG13G2 stack is listed under future scope |
| DSSI L/Q extraction and EM ↔ circuit co-simulation (Touchstone → Qucs-S N-port) | 🔭 Defined as future scope (§8) |

> **Note on the DSSI result files:** `em/dssi/results/*.csv` are the raw first-pass outputs of the FDTD post-processing script. The input-impedance extraction convention used for L and Q is to be finalized as part of the future work in §8, so those two curves should not be used as design values yet. The S-parameter curves are also invalid; see [`em/dssi/KNOWN_ISSUES.md`](em/dssi/KNOWN_ISSUES.md).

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

> Reference values are taken from Simone *et al.* V<sub>CC</sub> is not stated in the paper; **2.2575 V** was adopted empirically. Further tightening of the input match toward the reference S11 is part of the future scope.

### Simulation plots

All plots are in [`images/plots/`](images/plots) (110–170 GHz sweep unless noted).

| S11 (input return loss) | S21 (gain) |
|---|---|
| ![S11 vs frequency](images/plots/s11vsfreq.png) | ![S21 vs frequency](images/plots/s21vsfreq.png) |

| S22 (output return loss) | Noise figure |
|---|---|
| ![S22 vs frequency](images/plots/s22vsfreq.png) | ![Noise figure vs frequency](images/plots/noise_figure.png) |

| NF, NFmin and stability factors (μ, μ′) | Stability factors vs frequency |
|---|---|
| ![NF and stability factors](images/plots/noisefigure_stabilityfactorVsfreq.png) | ![Stability factor vs frequency](images/plots/stabilityfactorvsfreq.png) |

| Maximum available gain (G<sub>max</sub>) | Inductor Q-factor behaviour (0–10 GHz) |
|---|---|
| ![Gmax vs frequency](images/plots/gmaxvsfreq.png) | ![Inductor Q-factor](images/plots/inductorbehavior-qfactor.png) |

### Design views

| Schematic (Qucs-S) | Layout (KLayout) | EM model (openEMS) |
|---|---|---|
| ![schematic](images/130%20GHz%20cascode%20LNA%20schematic%20in%20Qucs-S%20using%20IHP%20SG13G2%20npn13G2%20HBTs.png) | ![klayout](images/Klayout.png) | ![openems](images/open-ems-simulation.png) |

---

## 4. Open-Source Toolchain & Tutorials

A major deliverable of this project is **documentation and tutorials** that lower the barrier to entry for open-source RFIC design:

📂 **[`Open-Source_Toolchain-Workflow_Tutorial/`](Open-Source_Toolchain-Workflow_Tutorial)**

| Part | Topic |
|---|---|
| 1–8 | Linux and Qucs-S installation on a Macintosh (Apple Silicon): container setup, desktop access, Qucs-S, Ngspice and PDK configuration |
| 9 | KLayout and openEMS on Linux-on-Mac: layout generation and EM simulation |

Supporting written material:

- [`commands/`](commands): command sheets (`IICLinux-Mac-Commands`, `LNA_Workflow_and_Commands`, `Install_Qucs-S_Ubuntu_26.04`, `Install_KLayout_Ubuntu_26.04`, `IHP_PDK_Setup_Commands`, `open_ems_simulation_English`).
- [`environment/SETUP.md`](environment/SETUP.md): environment summary and gotchas.
- [`spice/spiceinit.template`](spice/spiceinit.template): `.spiceinit` template.

Toolchain overview diagram: [`images/toolchain/Open-source-toolchain.png`](images/toolchain/Open-source-toolchain.png).

> The PDFs in [`tutorials/`](tutorials) are third-party/community reference material collected for convenience; credit belongs to their respective authors.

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

- Docker (developed on an Apple-Silicon Mac; Linux/x86-64 also works)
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

Follow the video series and `commands/` sheets in order. See [`environment/SETUP.md`](environment/SETUP.md) for the environment summary.

### Ngspice configuration

Copy [`spice/spiceinit.template`](spice/spiceinit.template) to `~/.spiceinit` and set your PDK model path. `set ngbehavior=hsa` is required.

### Run the circuit simulation

1. Copy `schematics/*.sch` into `/foss/designs/`.
2. Open `lna.sch` in Qucs-S and select Ngspice as the simulator.
3. Ensure the PDK libraries resolve (HBT: `cornerHBT.lib`, section `hbt_typ`; resistors: `cornerRES.lib`, `res_typ`; capacitors: `cornerCAP.lib`).
4. Run S-parameter, noise, stability and transient (P1dB) simulations.

### Run the DSSI EM simulation

```bash
cd /foss/designs
python3 em/dssi/dssi_layout.py            # generate GDS with gdstk
python3 em/dssi/dssi_to_openems.py        # build the CSXCAD model and run openEMS FDTD
python3 em/dssi/dssi_postprocess_final.py # post-process port data into S-parameters and plots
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

## 8. Scope for Future Work

This project establishes a working open-source flow from schematic to layout to EM simulation. The following directions can build directly on it:

- **EM-aware co-simulation:** export broadband (110–170 GHz) Touchstone files from openEMS and import them into Qucs-S as N-port blocks in place of the lumped passives, mirroring the reference paper's Fig. 6(b).
- **DSSI characterization:** finalize the port topology (2-port vs 4-port) and the input-impedance extraction (e.g. `Zin = Z0·(1+S11)/(1−S11)` from wave-decomposed S11) to obtain validated L and Q versus frequency.
- **Component-wise pipeline for L1, L2, L4:** replace the placeholder substrate/metal stack values and GDS layer tuples in [`futurework/touchstone_pipeline_v2`](futurework/touchstone_pipeline_v2) with the real SG13G2 stack data, then tune trace width to hit the target inductances (40 pH, 100 pH, 107 pH).
- **L3 bias choke (10 nH):** explore a high-impedance quarter-wave stub or multi-turn spiral as a dedicated design exercise (see `L3_RFC_note`). R1–R3 and C1–C6 stay as PDK compact models by design.
- **Topology refinement:** improve the input match toward the reference S11 and extend EM modeling to more of the passive network.
- **Cross-validation:** compare openEMS results against a commercial EM solver (e.g. CST on an x86-64 workstation) where access is available.
- **Environment hygiene:** pin exact tool versions (image tag, Qucs-S, Ngspice, openEMS, KLayout) in `environment/SETUP.md`, and finish the metadata in `CITATION.cff`.

---

## 9. Notes & Gotchas

- Files not saved under `/foss/designs/` are **lost when the container restarts**.
- openEMS port files use underscore-number naming (`port_ut_1`, not `port_ut1`).
- openEMS output uses `%` as the comment character: `np.loadtxt(fpath, comments='%')`.
- Ngspice `nf` / `nfmin` are already in dB; do not wrap in `dB()`.
- Key SG13G2 layers: TopMetal2 (134/0), TopVia2 (133/0), TopMetal1 (126/0), TopVia1 (125/0), Metal5 (67/0), Metal1 (8/0).
- When writing Python in the container terminal, use heredocs (`cat > f.py << 'EOF'`); pasting into `nano` can corrupt indentation.
- ARM64 constraint: x86-only commercial tools (e.g. CST) cannot run in this flow.

---

## 10. References & Acknowledgements

### Base paper (primary reference)

[1] G. Simone, M. Grund, M. Koch, S. Breun, R. Weigel and N. Franchi, "Validation of an Open-Source RFIC Design Flow Using a 130 GHz Low-Noise Amplifier," *2025 Asia-Pacific Microwave Conference (APMC)*, 2025, doi: [10.1109/APMC65046.2025.11378430](https://doi.org/10.1109/APMC65046.2025.11378430).

### Reference PDK

[2] IHP GmbH, **IHP Open Source PDK** (SG13G2 130 nm SiGe BiCMOS): <https://github.com/IHP-GmbH/IHP-Open-PDK>. Released under Apache-2.0; classified by IHP as *early access* for SG13G2. Documentation: <https://ihp-open-pdk-docs.readthedocs.io/en/latest/>.

### Related papers (in [`references/`](references))

[3] K. Herman *et al.*, "On the Versatility of the IHP BiCMOS Open Source and Manufacturable PDK," *IEEE Solid-State Circuits Magazine*, 2024, doi: [10.1109/MSSC.2024.3372907](https://doi.org/10.1109/MSSC.2024.3372907).

[4] K. Herman, R. Scholz and S. Andreev, "Reflections on the First European Open Source PDK by IHP – Experiences After One Year and Future Activities," *MIXDES*, 2024.

[5] M. Brinson and F. Salfelder, "Compact Device Modeling and Simulation with Qucs/Qucs-S/Xyce Modular Libraries," *28th Int. Conf. Mixed Design of Integrated Circuits and Systems (MIXDES)*, 2021.

[6] M. Chupilko, A. Kamkin *et al.*, "Survey of Open-source Flows for Digital Hardware Design," *2021 Ivannikov Memorial Workshop (IVMEM)*, doi: [10.1109/IVMEM53963.2021.00008](https://doi.org/10.1109/IVMEM53963.2021.00008).

[7] Schneider *et al.*, PAWR 2026, doi: [10.1109/PAWR69496.2026.11408537](https://doi.org/10.1109/PAWR69496.2026.11408537).

### Tools

[IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) · [Qucs-S](https://github.com/ra3xdh/qucs_s) · [Ngspice](https://ngspice.sourceforge.io/) · [KLayout](https://www.klayout.de/) · [openEMS](https://openems.de/) · [gdstk](https://github.com/heitzmann/gdstk)

### Acknowledgements

Thanks to Dr. Alok Kumar Saxena (IIT Jammu) for supervision, to the RISE-UP programme, and to IHP GmbH and the authors of the open-source tools above whose work makes projects like this possible.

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

Released under the [MIT License](LICENSE). The IHP Open PDK (Apache-2.0) and the third-party papers/tutorial PDFs retain their own licences and copyrights.
