import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert, stft
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
def env_band(lo, hi):
    b = sosfiltfilt(butter(4, [lo, hi], btype='bandpass', fs=sr, output='sos'), a)
    return np.abs(hilbert(b))
e60 = env_band(60, 100)
hop = int(0.01 * sr)
e = e60[:len(e60)//hop*hop].reshape(-1, hop).mean(1); t = np.arange(len(e)) * 0.01
print('60-100 Hz, 0.5 s bins 68-74 s:', [(round(s,1), round(float(e[(t>=s)&(t<s+0.5)].mean()),4)) for s in np.arange(68,74,0.5)])
# spectral shape of individual hits: energy in bands relative to total, around each hit
f, tt, Z = stft(a, fs=sr, nperseg=2048, noverlap=2048 - 256)
P = np.abs(Z) ** 2
def shape(t0):
    i = np.argmin(np.abs(tt - (t0 + 0.02)))
    p = P[:, i-1:i+2].mean(1)
    tot = p.sum()
    bands = [(20,60),(60,100),(100,200),(200,500),(500,2000)]
    return [round(float(p[(f>=lo)&(f<hi)].sum()/tot),3) for lo,hi in bands]
for t0 in [30.0, 40.0, 70.2, 70.63, 71.07, 71.5, 71.94, 72.37, 80.0]:
    print(t0, 'share 20-60,60-100,100-200,200-500,500-2k:', shape(t0))
