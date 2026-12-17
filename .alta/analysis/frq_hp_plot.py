import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import butter, sosfiltfilt, hilbert
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
hp = sosfiltfilt(butter(4, 2000, btype='highpass', fs=sr, output='sos'), a)
env = np.abs(hilbert(hp))
k = int(0.01 * sr)
env = np.convolve(env, np.ones(k) / k, mode='same')
t = np.arange(len(env)) / sr
th = 0.25 * np.percentile(env, 99)
fig, ax = plt.subplots(3, 1, figsize=(16, 10))
for axi, (lo, hi) in zip(ax, [(0, 20), (20, 50), (85, 115)]):
    m = (t >= lo) & (t < hi)
    axi.plot(t[m], env[m], lw=0.5)
    axi.axhline(th, color='r', lw=0.8)
    axi.set_title(f'2 kHz HP envelope {lo}-{hi} s (red = threshold 0.25 x p99)')
plt.tight_layout(); plt.savefig(r'C:\Users\82128\AppData\Local\Temp\frq_hp_env.png', dpi=70)
print('p99', round(np.percentile(env,99),4), 'median', round(np.median(env),5), 'th', round(th,4))
