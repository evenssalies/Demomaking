import numpy as np
from scipy.signal import stft
from scipy.ndimage import label

a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
f, t, Z = stft(a, fs=sr, nperseg=4096, noverlap=4096 - 512)
L = 20 * np.log10(np.abs(Z) + 1e-9)
hop = t[1] - t[0]
band = (f >= 1000) & (f <= 8000)

# narrowband contrast: bin level minus the mean level of neighbours 43-130 Hz away (broadband stripes lift both)
offs = range(8, 25)
floor = np.mean([np.roll(L, o, axis=0) for o in offs] + [np.roll(L, -o, axis=0) for o in offs], axis=0)
C = L - floor
C[~band] = -99

pre = int(round(0.1 / hop)); post = int(round(0.3 / hop)); N = C.shape[1]
rise = np.full_like(C, -99.0); sust = np.full_like(C, -99.0)
for i in range(pre, N - post):
    rise[:, i] = C[:, i] - C[:, i - pre:i].mean(1)
    sust[:, i] = C[:, i:i + post].mean(1)

def notes_for(rt, st, min_lines):
    on = (rise > rt) & (sust > st)
    # group bins into lines (adjacent bins merged)
    frames_hits = []
    for i in range(N):
        lab, n = label(on[:, i])
        frames_hits.append(n)
    frames = np.where(np.array(frames_hits) >= min_lines)[0]
    notes = []
    for fr in frames:
        if not notes or t[fr] - notes[-1] >= 0.25:
            notes.append(t[fr])
    return np.array(notes)

if __name__ == '__main__':
    for rt, st, ml in [(6, 4, 3), (6, 6, 3), (8, 6, 3), (6, 6, 2)]:
        n = notes_for(rt, st, ml)
        print(f'rise>{rt} sust>{st} lines>={ml}: total {len(n)}  0-15s {int((n < 15).sum())}  per10s',
              [int(((n >= s) & (n < s + 10)).sum()) for s in range(0, 190, 10)])
    n = notes_for(6, 6, 3)
    print('0-15s onsets (s):', np.round(n[n < 15], 2).tolist())
