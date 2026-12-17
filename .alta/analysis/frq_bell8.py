import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import stft

D = os.path.dirname(os.path.abspath(__file__))
a = np.load(os.path.join(D, "frq_wav.npy")).astype(float)
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=4096, noverlap=4096 - 256)  # 11.6 ms frames
L = 10 * np.log10(np.abs(Z) ** 2 + 1e-12)
band = (f >= 1000) & (f <= 8000)
offs = list(range(8, 25))
floor = np.mean([np.roll(L, o, axis=0) for o in offs] + [np.roll(L, -o, axis=0) for o in offs], axis=0)
C = L - floor  # narrowband contrast: a bell partial stands above its neighbours, a broadband stripe does not
C[~band] = -99
hop = t[1] - t[0]

# 1. partial discovery in the bell-only opening (0-15 s): bins above 12 dB for a good share of the time
open_m = t < 15
occ = (C[:, open_m] > 12).mean(1)
peaks = [k for k in range(3, len(f) - 3) if band[k] and occ[k] > 0.04 and occ[k] == occ[k - 3:k + 4].max()]
peaks = sorted(peaks, key=lambda k: -occ[k])[:24]
print("opening partials (Hz, occupancy):", [(round(f[k]), round(float(occ[k]), 2)) for k in sorted(peaks)])

# 2. onset per partial: its level 0.15 s after a quiet moment, minus the level before
S = np.stack([C[k - 1:k + 2].max(0) for k in peaks])
pre = int(round(0.15 / hop))
rise = np.full_like(S, -99.0)
rise[:, pre:] = S[:, pre:] - S[:, :-pre]
on = (rise > 10) & (S > 12)  # strong rise into a clearly audible partial

def notes(min_lines, win=0.1, refr=0.2):
    cnt = on.sum(0)
    fr = np.where(cnt >= min_lines)[0]
    out = []
    for i in fr:
        if not out or t[i] - out[-1] >= refr:
            out.append(t[i])
    return np.array(out)

n2 = notes(2)
print("min 2 lines: total", len(n2), "0-15 s", int((n2 < 15).sum()),
      "per10s", [int(((n2 >= s) & (n2 < s + 10)).sum()) for s in range(0, 190, 10)])
np.save(os.path.join(D, "bell_notes_v2.npy"), n2)

# overlays: opening and a drum section
for name, (t0, t1) in {"open": (0, 15), "drums": (40, 55)}.items():
    m = (t >= t0) & (t < t1)
    fig, ax = plt.subplots(figsize=(12, 4.5))
    ax.imshow(C[:, m][band], origin="lower", aspect="auto", cmap="magma",
              extent=[t[m][0], t[m][-1], 1000, 8000], vmin=-5, vmax=35)
    for x in n2[(n2 >= t0) & (n2 < t1)]:
        ax.axvline(x, color="cyan", lw=0.8)
    ax.set_title(f"bell detector v2, {t0}-{t1} s (cyan = onset)")
    plt.tight_layout()
    plt.savefig(os.path.join(D, f"bell_v2_{name}.png"), dpi=100)
    plt.close(fig)
print("ok")
