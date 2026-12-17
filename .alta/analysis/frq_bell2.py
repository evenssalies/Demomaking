import numpy as np
from scipy.signal import stft
from scipy.ndimage import uniform_filter1d

sr = 22050
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy')
f, t, Z = stft(a, fs=sr, nperseg=4096, noverlap=3584)   # ~186 ms hop, finer frequency
L = 20 * np.log10(np.abs(Z) + 1e-9)
hop = t[1] - t[0]
band = np.where((f >= 1000) & (f <= 6000))[0]
Lb = L[band]
# tonal: a partial stands out from its frequency neighbourhood (local peak, >12 dB above the mean of +-20 bins)
neigh = uniform_filter1d(Lb, size=41, axis=0, mode='nearest')
tonal = (Lb - neigh) > 12
K = max(2, int(round(0.4 / hop)))  # sustain: 0.4 s
n = Lb.shape[1]
score = np.zeros(n)
for i in range(n - K):
    before = Lb[:, i]
    after_min = Lb[:, i + 1:i + K + 1].min(axis=1)
    onset = tonal[:, i] & ((after_min - before) > 8)
    score[i] = onset.sum()
cand = [i for i in range(1, n - K) if score[i] >= 2 and score[i] >= score[i - 1] and score[i] > score[i + 1]]
times = []
for i in cand:
    if not times or t[i] - times[-1] > 0.4:
        times.append(t[i])
times = np.array(times)
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_bell_onsets.npy', times)
print('bell onsets', len(times))
print('per 10 s:', [int(((times >= s) & (times < s + 10)).sum()) for s in range(0, 190, 10)])
print('first 20 s:', np.round(times[times < 20], 2).tolist())
