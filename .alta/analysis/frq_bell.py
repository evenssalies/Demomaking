import numpy as np
from scipy.signal import stft
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sr = 22050
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy')
nper, nover = 2048, 1536
f, t, Z = stft(a, fs=sr, nperseg=nper, noverlap=nover)
L = 20 * np.log10(np.abs(Z) + 1e-9)
hop = t[1] - t[0]
band = (f >= 1000) & (f <= 6000)
K = int(round(0.25 / hop))          # sustain window: 0.25 s
Lb = L[band]
n = Lb.shape[1]
score = np.zeros(n)
for i in range(n - K):
    before = Lb[:, i]
    after_min = Lb[:, i + 1:i + K + 1].min(axis=1)
    rise = after_min - before          # sustained rise: stays above the onset level for K frames
    score[i] = (rise > 10).sum()       # number of partials that begin here and stay up
# candidate onsets: frames with >=2 sustained partials that are local maxima of score
cand = []
for i in range(1, n - K):
    if score[i] >= 2 and score[i] >= score[i - 1] and score[i] > score[i + 1]:
        cand.append(i)
# merge candidates within 0.15 s
times = []
for i in cand:
    ti = t[i]
    if not times or ti - times[-1] > 0.15:
        times.append(ti)
times = np.array(times)
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_bell_onsets.npy', times)
print('bell onsets', len(times))
print('per 10 s:', [int(((times >= s) & (times < s + 10)).sum()) for s in range(0, 190, 10)])
print('first 30 s:', np.round(times[times < 30], 2).tolist())
