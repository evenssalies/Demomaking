import numpy as np
from scipy.signal import stft, find_peaks

a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_pcm.npy')
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=1024, noverlap=768)
mag = np.abs(Z)
hop = t[1] - t[0]

def band(lo, hi):
    m = (f >= lo) & (f < hi)
    return mag[m].sum(axis=0)

kick = band(40, 150)
snare = band(1500, 5000)
# positive spectral flux per band: transients only
def flux(e):
    d = np.maximum(np.diff(e, prepend=e[0]), 0)
    return d / (e.mean() + 1e-9)

fk, fs_ = flux(kick), flux(snare)
score = fk + fs_
peaks, _ = find_peaks(score, height=np.percentile(score, 90), distance=int(0.12 / hop))
print('transient peaks', len(peaks))
blk = 5
for b0 in range(0, int(t[-1]) + 1, blk):
    m = (t[peaks] >= b0) & (t[peaks] < b0 + blk)
    kb = kick[(t >= b0) & (t < b0 + blk)].mean()
    sb = snare[(t >= b0) & (t < b0 + blk)].mean()
    print(f'{b0:3d}-{b0+blk:3d}s  peaks {int(m.sum()):3d}  kick {kb:8.1f}  snare {sb:8.1f}')
