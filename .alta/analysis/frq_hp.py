import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import butter, sosfiltfilt, hilbert

a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
def detect(fc, th_ratio, refrac=0.15):
    hp = sosfiltfilt(butter(4, fc, btype='highpass', fs=sr, output='sos'), a)
    env = np.abs(hilbert(hp))
    # smooth to 10 ms
    k = int(0.01 * sr)
    env = np.convolve(env, np.ones(k) / k, mode='same')
    th = th_ratio * np.percentile(env, 99)
    on = env > th
    idx = np.where(on & ~np.roll(on, 1))[0]
    times = []
    for i in idx:
        t = i / sr
        if not times or t - times[-1] >= refrac:
            times.append(t)
    return np.array(times), env, th

for fc in [1000, 2000]:
    for r in [0.15, 0.25, 0.4]:
        tm, _, th = detect(fc, r)
        print(f'fc {fc} th {r}: n {len(tm)}  per10s', [int(((tm >= s) & (tm < s + 10)).sum()) for s in range(0, 190, 10)])
