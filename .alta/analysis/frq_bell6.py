import numpy as np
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
for rt in [4, 6, 8]:
    for st in [-6, -3]:
        hit = (rise > rt) & (sust > st)
        frames = np.where(hit.sum(0) >= 2)[0]
        notes = []
        for fr in frames:
            if not notes or t[fr] - notes[-1] >= 0.2: notes.append(t[fr])
        notes = np.array(notes)
        print(f'rise>{rt} sust>{st}: n {len(notes)}  0-11s {int((notes<11).sum())}  per10s', [int(((notes>=s)&(notes<s+10)).sum()) for s in range(0,190,10)])
