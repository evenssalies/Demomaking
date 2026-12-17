import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
k = int(0.01 * sr)
def crossings(fc, th, lo, hi):
    hp = sosfiltfilt(butter(4, fc, btype='highpass', fs=sr, output='sos'), a)
    env = np.convolve(np.abs(hilbert(hp)), np.ones(k) / k, mode='same')
    seg = env[int(lo * sr):int(hi * sr)]
    on = seg > th
    idx = np.where(on & ~np.roll(on, 1))[0]
    t = idx / sr
    out = []
    for x in t:
        if not out or x - out[-1] >= 0.15: out.append(x)
    return len(out), round(np.percentile(seg, 99), 4)
for fc in [2000, 4000, 6000]:
    for th in [0.01, 0.02, 0.03]:
        n1, p = crossings(fc, th, 0, 11)      # no drums
        n2, _ = crossings(fc, th, 20, 45)     # drums
        print(f'fc {fc} th {th}: 0-11s (no drums) n={n1}  20-45s (drums) n={n2}  p99={p}')
