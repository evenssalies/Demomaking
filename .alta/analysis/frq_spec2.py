import numpy as np
from scipy.signal import stft
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sr = 22050
a = np.fromfile(r'C:\Users\82128\AppData\Local\Temp\frq_wav22k.raw', dtype='<i2').astype(np.float32) / 32767.0
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy', a)
print('seconds', round(len(a) / sr, 2))

f, t, Z = stft(a, fs=sr, nperseg=2048, noverlap=1536)
S = 20 * np.log10(np.abs(Z) + 1e-9)
fig, axes = plt.subplots(2, 1, figsize=(16, 9), dpi=80)
for ax, (t0, t1) in zip(axes, [(0, 70), (70, 183)]):
    m = (t >= t0) & (t < t1)
    ax.pcolormesh(t[m], f, S[:, m], vmin=S.max() - 90, vmax=S.max(), shading='auto', cmap='magma')
    ax.set_ylim(0, 8000)
    ax.set_xticks(np.arange(t0, t1, 2.5))
    ax.tick_params(axis='x', labelsize=7, rotation=90)
    ax.grid(True, color='w', alpha=0.2)
fig.savefig(r'C:\Users\82128\AppData\Local\Temp\frq_spec_wav.png', bbox_inches='tight')
print('ok')
