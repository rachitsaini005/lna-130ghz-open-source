# Designing a 130 GHz Low-Noise Amplifier Using Open-Source Tools

An open-source design and simulation study of a 130 GHz SiGe cascode
low-noise amplifier (LNA) using the IHP SG13G2 130 nm SiGe BiCMOS PDK.
The project uses Qucs-S, Ngspice, KLayout, gdstk and openEMS, and
documents an ARM64/Apple Silicon-compatible toolchain.

**Research internship:** RISE-UP Summer 2026, Department of Electrical
Engineering, IIT Jammu\
**Researcher:** Rachit Saini, Electrical Engineering, Thapar Institute
of Engineering & Technology, Patiala\
**Supervisor:** Dr. Alok Kumar Saxena, Assistant Professor, Department
of Electrical Engineering, IIT Jammu

## 1. Motivation

Commercial RFIC design environments can involve substantial
software-licensing costs, creating barriers for students and academic
laboratories. This project explored an open-source workflow using the
IHP SG13G2 PDK and tools including Qucs-S, Ngspice, KLayout and openEMS.

The project had two connected objectives: 1. Reproduce and study a
published 130 GHz SiGe cascode LNA design. 2. Document a practical
open-source toolchain, including an approach for running the required
Linux-based EDA environment on an Apple Silicon Mac through Docker and
the `hpretl/iic-osic-tools` container.

The project was simulation- and modelling-based. No chip fabrication or
physical hardware implementation was undertaken.

## 2. Main Contributions

-   Developed and simulated a 130 GHz cascode LNA using the IHP SG13G2
    PDK in Qucs-S.
-   Configured and used Ngspice for AC analyses and relevant LNA
    performance measurements, while using Qucsator where required for DC
    operating-point/bias analysis.
-   Investigated S-parameters, gain, noise and stability behaviour and
    compared the simulated response with the reference publication.
-   Created the physical layout of the input differential stacked-spiral
    inductor (DSSI) and carried out its electromagnetic modelling in
    openEMS.
-   Used KLayout and Python-assisted gdstk scripts for layout-related
    work and geometry generation.
-   Developed an Apple Silicon-compatible workflow using Docker,
    `hpretl/iic-osic-tools`, Linux, noVNC and the open-source EDA
    applications.
-   Prepared a nine-part, screen-recorded tutorial series with captions,
    alongside setup notes and command references, to help future interns
    and visiting researchers reproduce the environment and workflow.

## 3. LNA Results: Initial Submission and Subsequent Optimisation

The project progressed through two result stages. They are shown
separately to preserve the development history and distinguish the
results included in the internship submission from the subsequent work.

### 3.1 Initial result submitted during the internship

During the initial reproduction and parameter-troubleshooting stage, the
supply voltage was not specified in the reference paper. An empirical
value of approximately **2.2575 V** was therefore used while tuning the
circuit against the published response.

  Metric                                              Initial submitted result
  --------------------------- ------------------------------------------------
  Supply voltage used           Approximately 2.2575 V (empirically estimated)
  Forward transmission, S21                              Approximately 12.1 dB

These values represent the result stage submitted as part of the
internship project.

### 3.2 Follow-up result after clarification from the original paper's author

After the internship submission, further work was carried out on the
circuit. The original paper's author confirmed that the reference design
used a **2.5 V supply voltage**. The circuit was then re-optimised,
including adjustments to several component values, to obtain a response
closer to the published design.

  -----------------------------------------------------------------------
  Metric                                       Follow-up optimised result
  ------------------------------ ----------------------------------------
  Supply voltage used            2.5 V (confirmed by the original paper's
                                                                  author)

  Forward transmission, S21                         Approximately 12.2 dB
  -----------------------------------------------------------------------

The improvement to approximately 12.2 dB was not due solely to changing
the supply voltage: it followed additional optimisation of multiple
circuit component values. The 2.5 V result is the subsequent,
post-submission iteration and should not be confused with the initial
internship-submission result.

**Reporting note:** The approximately 12.1 dB and 12.2 dB figures above
refer to the two S21 result stages. Other performance metrics should be
associated with the particular simulation run and its corresponding
plots; they should not automatically be assumed to have the same values
across both iterations.

## 4. Circuit Simulation Workflow

-   **Qucs-S:** Schematic development, PDK integration, circuit setup
    and simulation workflow.
-   **Ngspice:** AC simulation, parameter analysis and debugging for the
    LNA.
-   **Qucsator:** DC analysis and operating-point/bias checks where
    required.
-   **IHP SG13G2 PDK:** Device models and process-related design
    resources.

The work involved resolving simulator configuration issues, checking
transistor operating conditions, studying impedance matching and using
S-parameter and other analysis results to guide circuit adjustments.

## 5. Layout and Electromagnetic Modelling

The input differential stacked-spiral inductor (DSSI) was modelled as a
physical layout and investigated using an electromagnetic simulation
workflow.

-   **KLayout:** Layout construction and layer configuration.
-   **gdstk:** Python-assisted layout generation/manipulation.
-   **openEMS:** Geometry construction, material assignment, meshing,
    boundary conditions and FDTD electromagnetic simulation.

The completed EM work focused on the input DSSI. The output transformer
was not independently laid out and simulated as part of this work.

## 6. Apple Silicon Open-Source Toolchain

A significant part of the project was establishing a workable
Linux-based EDA environment on an Apple Silicon Mac.

The workflow used Docker on macOS to run the `hpretl/iic-osic-tools`
image. The Linux desktop environment was accessed through noVNC in a
local browser. Qucs-S, the IHP PDK, Ngspice, KLayout and openEMS were
then used within that environment.

The setup and troubleshooting process was documented so that another
researcher could follow the steps rather than having to independently
resolve the same installation and integration issues.

### Tutorial deliverable

A nine-part, screen-recorded tutorial series was prepared, with captions
and supporting documentation. It covers the environment setup and
proceeds through the relevant circuit, layout and EM-simulation
workflow.

See: - `Open-Source_Toolchain-Workflow_Tutorial/` - `commands/` -
`environment/SETUP.md`

## 7. Repository Structure

``` text
.
├── Open-Source_Toolchain-Workflow_Tutorial/  # Nine-part video tutorial series
├── commands/                                 # Installation and workflow command sheets
├── docs/                                     # Project and internship documentation
├── em/dssi/                                  # DSSI layout, openEMS setup and results
├── environment/                              # Toolchain setup notes
├── futurework/                               # Further EM/T​​ouchstone workflow development
├── images/                                   # Layouts, plots and workflow figures
├── references/                               # Reference literature
├── schematics/                               # Qucs-S circuit schematics
├── spice/                                    # Ngspice configuration resources
└── tutorials/                                # Supporting reference material
```

## 8. Scope and Future Work

The following items were not completed as part of the reported work and
remain possible extensions:

-   Importing the DSSI's EM-extracted Touchstone model into the complete
    LNA schematic for EM-aware circuit co-simulation.
-   Completing and validating a full EM-to-circuit co-simulation flow
    for the complete LNA.
-   Further calibration and validation of component-wise EM models
    against the full IHP SG13G2 process stack.
-   Extending EM modelling to additional passive structures, including
    the output transformer.
-   Further optimisation of the LNA response and comparison across
    additional simulation conditions.

The repository may contain exploratory scripts or partial pipeline work
for some of these directions; their presence should not be interpreted
as completed, validated EM-aware co-simulation.

## 9. References and Acknowledgements

The project was guided by the published work:

G. Simone, M. Grund, M. Koch, S. Breun, R. Weigel and N. Franchi,
"Validation of an Open-Source RFIC Design Flow Using a 130 GHz Low-Noise
Amplifier," 2025 Asia-Pacific Microwave Conference (APMC), 2025.

The work used the IHP SG13G2 open PDK and the open-source EDA tools and
resources acknowledged in the repository.

I thank Dr. Alok Kumar Saxena for supervising the research project, and
the researchers and laboratory members at IIT Jammu who provided
technical discussions and guidance during the work.

## 10. Project Nature

This was a simulation, circuit-design, layout and
electromagnetic-modelling project. The work did not include fabrication,
tape-out or physical measurement of a fabricated LNA.
