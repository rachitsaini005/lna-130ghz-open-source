# Environment

| Item | Value |
|---|---|
| Container image | `hpretl/iic-osic-tools` (tag: TODO) |
| Host | Apple Silicon (ARM64) |
| Access | noVNC at http://localhost/vnc.html |
| Designs mount | `~/eda/designs` -> `/foss/designs/` |
| PDK | IHP SG13G2 at `/foss/pdks/ihp-sg13g2/` |
| Qucs-S | TODO version |
| Ngspice | TODO version |
| openEMS | TODO version |
| KLayout | TODO version (tech file `sg13g2.lyt`) |
| gdstk | 1.0.0 |

## Gotchas

- Files not saved under `/foss/designs/` are lost when the container restarts.
- openEMS port files use underscore-number naming (`port_ut_1`, not `port_ut1`).
- openEMS output uses `%` for comments: `np.loadtxt(fpath, comments='%')`.
- Key layers: TopMetal2 (126/0), TopMetal1 (125/0), TopVia1 (134/0), Metal5 (67/0), Metal1 (8/0).
