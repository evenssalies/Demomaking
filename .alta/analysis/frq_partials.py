import numpy as np
from scipy.signal import stft, find_peaks
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=4096, noverlap=4096 - 512)  # 2.7 Hz bins? (5.4 Hz), hop 23 ms
L = 20 * np.log10(np.abs(Z) + 1e-9)
hop = t[1] - t[0]
m = (t >= 0) & (t < 19)
seg = L[:, m]
# frames that are loud: bell alone, take the top half
frame_level = seg.max(0)
loud = frame_level > np.percentile(frame_level, 50)
S = seg[:, loud]
med = np.median(S, 1)
# partial = bin that is a local peak in the median spectrum and stays up in >=70% of loud frames
pk, _ = find_peaks(med, height=np.percentile(med, 98), distance=6)
pres = [(round(f[p], 1), round(float((S[p] > med[p] - 3).mean()), 2)) for p in pk]
pres = [x for x in pres if x[0] >= 300 and x[1] >= 0.5]
print('stable partials (Hz, presence) 0-19 s:', pres[:40])
print('n', len(pres))
