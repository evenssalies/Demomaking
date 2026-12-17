import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import stft
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=4096, noverlap=4096 - 512)
L = 20 * np.log10(np.abs(Z) + 1e-9)
hop = t[1] - t[0]
guess = [1415, 2000, 2400, 4100, 5500, 5750, 6200, 6950, 7350]
m0 = (t < 12)
lines = []
for g in guess:
    sel = (f >= g - 60) & (f <= g + 60)
    lines.append(float(f[sel][np.argmax(L[sel][:, m0].max(1))]))
lines = np.array(lines)
print('line freqs', np.round(lines, 0).tolist())
bins = [np.where(np.abs(f - x) <= 12)[0] for x in lines]
S = np.stack([L[b].max(0) for b in bins])          # per line: loudest bin in its window, per frame
# onset: rise over the last 0.1 s, and the line is still up 0.3 s later
pre = int(round(0.1 / hop)); post = int(round(0.3 / hop))
N = S.shape[1]
rise = np.full_like(S, -99.0); sust = np.full_like(S, -99.0)
for i in range(pre, N - post):
    rise[:, i] = S[:, i] - S[:, i - pre:i].mean(1)
    sust[:, i] = S[:, i + post] - S[:, i]
hit = (rise > 10) & (sust > -3)
frame_hits = hit.sum(0)
frames = np.where(frame_hits >= 2)[0]
notes = []
for fr in frames:
    if not notes or t[fr] - notes[-1] >= 0.2:
        notes.append(t[fr])
notes = np.array(notes)
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_bell5_onsets.npy', notes)
print('notes', len(notes))
print('per 10 s:', [int(((notes >= s) & (notes < s + 10)).sum()) for s in range(0, 190, 10)])
print('first 20:', np.round(notes[:20], 2).tolist())
