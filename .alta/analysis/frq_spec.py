import base64, sys
import numpy as np
from scipy.signal import stft

raw = open(r'C:\Users\82128\.alta\browser\files\frq-pcm-b64.txt').read().strip().strip('"')
a = np.frombuffer(base64.b64decode(raw), dtype='<i2').astype(np.float32) / 32767.0
sr = 22050
print('samples', len(a), 'seconds', round(len(a) / sr, 2), 'peak', float(np.abs(a).max()))
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_pcm.npy', a)

f, t, Z = stft(a, fs=sr, nperseg=2048, noverlap=1536)
S = 20 * np.log10(np.abs(Z) + 1e-9)
try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(16, 6), dpi=80)
    ax.pcolormesh(t, f, S, vmin=S.max() - 80, vmax=S.max(), shading='auto', cmap='magma')
    ax.set_ylim(0, 6000)
    ax.set_xticks(np.arange(0, t[-1], 5))
    ax.grid(True, color='w', alpha=0.25)
    ax.set_xlabel('s'); ax.set_ylabel('Hz')
    fig.savefig(r'C:\Users\82128\AppData\Local\Temp\frq_spec.png', bbox_inches='tight')
    print('png ok')
except Exception as e:
    print('no matplotlib:', e)
