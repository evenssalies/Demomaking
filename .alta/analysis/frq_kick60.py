import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert, find_peaks
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
for lo, hi in [(60, 100), (80, 100)]:
    b = sosfiltfilt(butter(4, [lo, hi], btype='bandpass', fs=sr, output='sos'), a)
    hop = int(0.01 * sr)
    e = np.abs(hilbert(b))
    e = e[:len(e)//hop*hop].reshape(-1, hop).mean(1)
    t = np.arange(len(e)) * 0.01
    print(f'{lo}-{hi} Hz: p99 {np.percentile(e,99):.4f} median {np.median(e):.5f}')
    print('  0-20 s per 1s:', [round(float(e[(t>=s)&(t<s+1)].max()),4) for s in range(0,20)])
    pk, _ = find_peaks(e, height=0.3*np.percentile(e, 99), distance=30)
    T = t[pk]
    print('  hits n', len(T), 'first 6', np.round(T[:6], 2).tolist())
    gaps = [(round(float(T[i]),2), round(float(T[i+1]),2)) for i in range(len(T)-1) if T[i+1]-T[i] > 1.0]
    print('  gaps >1 s', gaps)
