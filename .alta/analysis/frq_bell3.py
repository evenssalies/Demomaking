import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import stft
from scipy.ndimage import median_filter, uniform_filter1d

a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=2048, noverlap=2048 - 256)   # hop ~11.6 ms
L = 20 * np.log10(np.abs(Z) + 1e-9)
band = np.where((f >= 1000) & (f <= 8000))[0]
Lb = L[band]
# narrow line: stands out from its neighbours in frequency (+-6 bins = +-65 Hz)
loc = median_filter(Lb, size=(13, 1))
line = (Lb - loc) > 8
# onset: rises >12 dB over the ~60-120 ms before, and stays up for ~0.2 s after
pre = uniform_filter1d(Lb, size=10, axis=1, origin=0)  # mean over ~116 ms ending at n
pre_m = np.full_like(Lb, -200.0)
pre_m[:, 10:] = np.stack([Lb[:, i - 10:i].mean(1) for i in range(10, Lb.shape[1])], 1)
post_m = np.full_like(Lb, -200.0)
N = Lb.shape[1]
post_m[:, :N - 18] = np.stack([Lb[:, i:i + 18].mean(1) for i in range(N - 18)], 1)
onset = line & ((Lb - pre_m) > 12) & ((post_m - pre_m) > 6)
cnt = onset.sum(0)                       # number of lines starting per frame
frame_ok = cnt <= 25                     # broadband clicks start many lines at once: drop them
hits = np.where(onset & frame_ok[None, :])
frames = np.unique(hits[1])
# group frames within 60 ms; a note needs >= 2 lines starting in the group
groups = []
for fr in frames:
    if groups and fr - groups[-1][-1] <= 5:
        groups[-1].append(fr)
    else:
        groups.append([fr])
notes = []
for g in groups:
    sel = np.isin(hits[1], g)
    fbins = np.unique(hits[0][sel])
    if len(fbins) >= 2:
        notes.append(t[g[0]] if False else t[g[0]])
notes = np.array(notes)
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_bell3_onsets.npy', notes)
print('notes', len(notes))
print('per 10 s:', [int(((notes >= s) & (notes < s + 10)).sum()) for s in range(0, 190, 10)])
print('first 25:', np.round(notes[:25], 2).tolist())
# overlay on the 0-25 s spectrogram
m8 = f <= 8000
lo_v, hi_v = np.percentile(L[m8], 5), np.percentile(L[m8], 99.9)
fig, ax = plt.subplots(1, 1, figsize=(16, 5))
tm = t < 25
ax.imshow(L[m8][:, tm], origin='lower', aspect='auto', extent=[0, 25, 0, 8000], vmin=lo_v, vmax=hi_v, cmap='magma')
for n in notes[notes < 25]:
    ax.axvline(n, color='cyan', lw=0.8, alpha=0.8)
ax.set_title('bell note onsets (cyan) 0-25 s')
plt.tight_layout(); plt.savefig(r'C:\Users\82128\AppData\Local\Temp\frq_bell3_overlay.png', dpi=80)
