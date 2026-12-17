import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import stft
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=4096, noverlap=4096 - 512)
L = 20 * np.log10(np.abs(Z) + 1e-9)
hop = t[1] - t[0]
lines = np.array([1448.0, 1997.0, 2374.0, 4140.0, 5518.0, 5749.0, 6196.0, 6950.0, 7364.0])
bins = [np.where(np.abs(f - x) <= 12)[0] for x in lines]
S = np.stack([L[b].max(0) for b in bins])
pre = int(round(0.1 / hop)); post = int(round(0.3 / hop)); N = S.shape[1]
rise = np.full_like(S, -99.0); sust = np.full_like(S, -99.0)
for i in range(pre, N - post):
    rise[:, i] = S[:, i] - S[:, i - pre:i].mean(1)
    sust[:, i] = S[:, i + post] - S[:, i]
hit = (rise > 6) & (sust > -3)
def notes_for(minlines):
    frames = np.where(hit.sum(0) >= minlines)[0]
    out = []
    for fr in frames:
        if not out or t[fr] - out[-1] >= 0.2: out.append(t[fr])
    return np.array(out)
for m in [2, 3, 4]:
    n = notes_for(m)
    print(f'>= {m} lines: total {len(n)}  0-15s {int((n<15).sum())}  per10s', [int(((n>=s)&(n<s+10)).sum()) for s in range(0,190,10)])
n = notes_for(3)
print('>=3 lines, 0-15 s onsets:', np.round(n[n < 15], 2).tolist())
m15 = f <= 8000
lo_v, hi_v = np.percentile(L[m15][:, t < 15], 5), np.percentile(L[m15][:, t < 15], 99.8)
fig, ax = plt.subplots(2, 1, figsize=(16, 8))
for axi, (lo, hi) in zip(ax, [(0, 15), (40, 55)]):
    tm = (t >= lo) & (t < hi)
    axi.imshow(L[m15][:, tm], origin='lower', aspect='auto', extent=[lo, hi, 0, 8000], vmin=lo_v, vmax=hi_v, cmap='magma')
    for x in n[(n >= lo) & (n < hi)]: axi.axvline(x, color='cyan', lw=0.9)
    axi.set_title(f'{lo}-{hi} s, >=3 lines onsets (cyan)')
plt.tight_layout(); plt.savefig(r'C:\Users\82128\AppData\Local\Temp\frq_bell7.png', dpi=70)
