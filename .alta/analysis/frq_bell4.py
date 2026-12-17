import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import stft
from scipy.ndimage import median_filter

a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=2048, noverlap=2048 - 256)   # hop ~11.6 ms
L = 20 * np.log10(np.abs(Z) + 1e-9)
band = np.where((f >= 1000) & (f <= 8000))[0]
Lb = L[band]
hop = t[1] - t[0]
# narrow line: >8 dB above the median of its +-6-bin neighbourhood, and above the band's median level
loc = median_filter(Lb, size=(13, 1))
line = ((Lb - loc) > 8) & (Lb > np.median(Lb) + 6)
MIN = int(round(0.25 / hop))  # a partial must last >= 0.25 s
# persistence: keep only runs of >= MIN frames (gaps of 1 frame bridged)
persist = np.zeros_like(line)
for k in range(line.shape[0]):
    row = line[k]
    i = 0; n = row.shape[0]
    while i < n:
        if row[i]:
            j = i
            while j < n and (row[j] or (j + 1 < n and row[j + 1])):
                j += 1
            if j - i >= MIN:
                persist[k, i:j] = True
            i = j
        else:
            i += 1
start = persist & ~np.roll(persist, 1, axis=1)
start[:, 0] = persist[:, 0]
# partials starting in the same ~60 ms window form one note; a note needs >= 2 partials
fr_idx, cnt = np.unique(np.where(start)[1], return_counts=True)
starts_per_frame = np.zeros(Lb.shape[1], int); starts_per_frame[fr_idx] = cnt
notes = []
i = 0; n = Lb.shape[1]
frames = np.where(starts_per_frame > 0)[0]
groups = []
for fr in frames:
    if groups and fr - groups[-1][-1] <= 5:
        groups[-1].append(fr)
    else:
        groups.append([fr])
for g in groups:
    sel = start[:, g].any(1)
    if sel.sum() >= 2:
        notes.append(t[g[0]])
notes = np.array(notes)
np.save(r'C:\Users\82128\AppData\Local\Temp\frq_bell4_onsets.npy', notes)
print('notes', len(notes), 'persistent frames %', round(100 * persist.mean(), 2))
print('per 10 s:', [int(((notes >= s) & (notes < s + 10)).sum()) for s in range(0, 190, 10)])
print('first 25:', np.round(notes[:25], 2).tolist())
m8 = f <= 8000
lo_v, hi_v = np.percentile(L[m8], 5), np.percentile(L[m8], 99.9)
fig, ax = plt.subplots(2, 1, figsize=(16, 8))
for axi, (lo, hi) in zip(ax, [(0, 25), (90, 115)]):
    tm = (t >= lo) & (t < hi)
    axi.imshow(L[m8][:, tm], origin='lower', aspect='auto', extent=[lo, hi, 0, 8000], vmin=lo_v, vmax=hi_v, cmap='magma')
    for nn in notes[(notes >= lo) & (notes < hi)]:
        axi.axvline(nn, color='cyan', lw=0.8, alpha=0.8)
    axi.set_title(f'{lo}-{hi} s, onsets cyan')
plt.tight_layout(); plt.savefig(r'C:\Users\82128\AppData\Local\Temp\frq_bell4_overlay.png', dpi=80)
