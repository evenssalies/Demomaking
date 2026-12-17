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
C = L - floor  # narrowband contrast: a bell partial stands above its neighbours
C[~band] = -99
hop = t[1] - t[0]

# 1. bell partials: lines lit in the bell-only opening (0-15 s)
open_m = t < 15
occ = (C[:, open_m] > 12).mean(1)
peaks = [k for k in range(3, len(f) - 3) if band[k] and occ[k] > 0.04 and occ[k] == occ[k - 3:k + 4].max()]
peaks = sorted(peaks, key=lambda k: -occ[k])[:24]
S = np.stack([C[k - 1:k + 2].max(0) for k in peaks])  # level of each partial per frame

# 2. a partial starts a note when it rises >= 10 dB within 0.15 s, sits above 15 dB,
#    and is still >= 6 dB above its level before the rise 0.3 s later (ticks die sooner)
pre = int(round(0.15 / hop))
hold = int(round(0.3 / hop))
n = S.shape[1]
rise = np.full(S.shape, -99.0)
rise[:, pre:] = S[:, pre:] - S[:, :-pre]
sust = np.full(S.shape, -99.0)
for i in range(pre, n - hold):
    sust[:, i] = S[:, i + hold] - S[:, i - pre]
ev = (rise > 10) & (S > 15) & (sust > 6)

# 3. a note = at least 2 partials starting in the same frame; refractory 0.3 s
cnt = ev.sum(0)
out = []
for i in np.where(cnt >= 2)[0]:
    if not out or t[i] - out[-1] >= 0.3:
        out.append(t[i])
times = np.array(out)
print("partials", len(peaks), "onsets total", len(times), "0-15 s", int((times < 15).sum()),
      "per10s", [int(((times >= s) & (times < s + 10)).sum()) for s in range(0, 190, 10)])
print("0-15 s onset times:", [round(float(x), 2) for x in times[times < 15]])
np.save(os.path.join(D, "bell_notes_v3.npy"), times)

for name, (t0, t1) in {"open": (0, 15), "drums": (40, 55)}.items():
    m = (t >= t0) & (t < t1)
    fig, ax = plt.subplots(figsize=(12, 4.5))
    ax.imshow(C[:, m][band], origin="lower", aspect="auto", cmap="magma",
              extent=[t[m][0], t[m][-1], 1000, 8000], vmin=-5, vmax=35)
    for x in times[(times >= t0) & (times < t1)]:
        ax.axvline(x, color="cyan", lw=1.0)
    ax.set_title(f"bell detector v3, {t0}-{t1} s (cyan = onset)")
    plt.tight_layout()
    plt.savefig(os.path.join(D, f"bell_v3_{name}.png"), dpi=100)
    plt.close(fig)
print("ok")
