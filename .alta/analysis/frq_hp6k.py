import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
k = int(0.01 * sr)
hp = sosfiltfilt(butter(4, 6000, btype='highpass', fs=sr, output='sos'), a)
env = np.convolve(np.abs(hilbert(hp)), np.ones(k) / k, mode='same')
for th in [0.02, 0.03, 0.05]:
    on = env > th
    idx = np.where(on & ~np.roll(on, 1))[0]
    out = []
    for x in idx / sr:
        if not out or x - out[-1] >= 0.15: out.append(x)
    out = np.array(out)
    print(f'th {th}: n {len(out)} per10s', [int(((out >= s) & (out < s + 10)).sum()) for s in range(0, 190, 10)])
