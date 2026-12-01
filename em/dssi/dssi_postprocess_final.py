import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

sim_dir = "/foss/designs/dssi_sim2"
Z0      = 50.0

def read_port(fname):
    fpath = os.path.join(sim_dir, fname)
    data  = np.loadtxt(fpath, comments='%')
    return data[:, 0], data[:, 1]

print("Reading port files from dssi_sim2...")
t,  ut1 = read_port('port_ut_1')
_,  it1 = read_port('port_it_1')
_,  ut2 = read_port('port_ut_2')
_,  it2 = read_port('port_it_2')

print(f"Time steps : {len(t)}")
print(f"Time range : {t[0]:.3e} to {t[-1]:.3e} s")
print(f"Max |ut1|  : {np.max(np.abs(ut1)):.4e}")
print(f"Max |it1|  : {np.max(np.abs(it1)):.4e}")

# ── FFT ───────────────────────────────────────────────
dt       = t[1] - t[0]
n        = len(t)
freq_all = np.fft.rfftfreq(n, d=dt)

UT1 = np.fft.rfft(ut1)
IT1 = np.fft.rfft(it1)
UT2 = np.fft.rfft(ut2)
IT2 = np.fft.rfft(it2)

# ── Restrict to 0.1–20 GHz ───────────────────────────
mask     = (freq_all >= 0.1e9) & (freq_all <= 20e9)
freq     = freq_all[mask]
freq_GHz = freq / 1e9

U1 = UT1[mask]; I1 = IT1[mask]
U2 = UT2[mask]; I2 = IT2[mask]

# ── S-parameters ─────────────────────────────────────
a1 = 0.5 * (U1 + Z0 * I1)
b1 = 0.5 * (U1 - Z0 * I1)
b2 = 0.5 * (U2 - Z0 * I2)

S11    = b1 / (a1 + 1e-30)
S21    = b2 / (a1 + 1e-30)
S11_dB = 20 * np.log10(np.abs(S11) + 1e-12)
S21_dB = 20 * np.log10(np.abs(S21) + 1e-12)

# ── Inductance & Q-factor ─────────────────────────────
Z11   = U1 / (I1 + 1e-30)
omega = 2 * np.pi * freq
L_nH  = np.imag(Z11) / omega * 1e9
Q     = np.imag(Z11) / (np.real(Z11) + 1e-30)

# ── Print key results ─────────────────────────────────
print("\n" + "="*60)
print(f"{'Freq':>7}  {'L(nH)':>8}  {'Q':>7}  {'S11(dB)':>9}  {'S21(dB)':>9}")
print("="*60)
for f_t in [0.5, 1.0, 2.0, 5.0, 10.0, 15.0, 20.0]:
    idx = np.argmin(np.abs(freq_GHz - f_t))
    print(f"{f_t:>6.1fG  "
          f"{L_nH[idx]:>8.4f}  "
          f"{Q[idx]:>7.2f}  "
          f"{S11_dB[idx]:>9.2f}  "
          f"{S21_dB[idx]:>9.2f}")
print("="*60)

# ── Save CSVs ─────────────────────────────────────────
base = "/foss/designs"
np.savetxt(f"{base}/dssi_S11.csv",
    np.column_stack([freq_GHz, S11_dB]),
    header="Freq_GHz,S11_dB", delimiter=",", comments='')
np.savetxt(f"{base}/dssi_S21.csv",
    np.column_stack([freq_GHz, S21_dB]),
    header="Freq_GHz,S21_dB", delimiter=",", comments='')
np.savetxt(f"{base}/dssi_L.csv",
    np.column_stack([freq_GHz, L_nH]),
    header="Freq_GHz,L_nH", delimiter=",", comments='')
np.savetxt(f"{base}/dssi_Q.csv",
    np.column_stack([freq_GHz, Q]),
    header="Freq_GHz,Q_factor", delimiter=",", comments='')

# ── Plot ──────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('DSSI Inductor — openEMS EM Simulation Results', fontsize=14)

axes[0,0].plot(freq_GHz, S11_dB, 'b-', lw=2)
axes[0,0].set_xlabel('Frequency (GHz)')
axes[0,0].set_ylabel('S11 (dB)')
axes[0,0].set_title('Return Loss (S11)')
axes[0,0].grid(True); axes[0,0].set_xlim([0.1, 20])

axes[0,1].plot(freq_GHz, S21_dB, 'r-', lw=2)
axes[0,1].set_xlabel('Frequency (GHz)')
axes[0,1].set_ylabel('S21 (dB)')
axes[0,1].set_title('Insertion Loss (S21)')
axes[0,1].grid(True); axes[0,1].set_xlim([0.1, 20])

axes[1,0].plot(freq_GHz, L_nH, 'g-', lw=2)
axes[1,0].set_xlabel('Frequency (GHz)')
axes[1,0].set_ylabel('Inductance (nH)')
axes[1,0].set_title('Inductance vs Frequency')
axes[1,0].grid(True); axes[1,0].set_xlim([0.1, 20])

axes[1,1].plot(freq_GHz, Q, 'm-', lw=2)
axes[1,1].set_xlabel('Frequency (GHz)')
axes[1,1].set_ylabel('Q-factor')
axes[1,1].set_title('Quality Factor vs Frequency')
axes[1,1].grid(True); axes[1,1].set_xlim([0.1, 20])
axes[1,1].set_ylim(bottom=0)

plt.tight_layout()
plt.savefig(f"{base}/dssi_results_final.png", dpi=150, bbox_inches='tight')
print(f"\nSaved: {base}/dssi_results_final.png")
print("Saved: dssi_S11.csv, dssi_S21.csv, dssi_L.csv, dssi_Q.csv")
