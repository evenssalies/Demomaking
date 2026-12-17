import numpy as np
from scipy.signal import stft, find_peaks

sr = 22050
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy')
f, t, Z = stft(a, fs=sr, nperseg=2048, noverlap=1536)
hop = t[1] - t[0]
m = (f >= 70) & (f <= 110)
e = np.abs(Z[m]).sum(axis=0)
e_db = 20 * np.log10(e + 1e-9)
# onset strength: rise of the 80-100 Hz energy over ~60 ms
d = np.maximum(e_db - np.roll(e_db, 3), 0)
d[:3] = 0
peaks, props = find_peaks(d, height=np.percentile(d, 95), distance=int(0.25 / hop))
kicks = t[peaks]
print('kick-like hits', len(kicks), 'median height dB', round(float(np.median(props['peak_heights'])), 1))
print('per 5 s:', [int(((kicks >= s) & (kicks < s + 5)).sum()) for s in range(0, 185, 5)])
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_kicks.npy', kicks)
