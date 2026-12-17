import numpy as np
from scipy.signal import stft
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sr = 22050
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy')
f, t, Z = stft(a, fs=sr, nperseg=4096, noverlap=3584)
S = 20 * np.log10(np.abs(Z) + 1e-9)
fig, axes = plt.subplots(2, 1, figsize=(16, 9), dpi=80)
for ax, (t0, t1) in zip(axes, [(0, 20), (90, 110)]):
    m = (t >= t0) & (t < t1)
    ax.pcolormesh(t[m], f, S[:, m], vmin=S.max() - 90, vmax=S.max(), shading='auto', cmap='magma')
    ax.set_ylim(0, 6000)
    ax.set_xticks(np.arange(t0, t1, 1))
    ax.tick_params(axis='x', labelsize=7)
    ax.grid(True, color='w', alpha=0.15)
fig.savefig(r'C:\Users\82128\AppData\Local\Temp\frq_spec_zoom.png', bbox_inches='tight')
print('ok')
