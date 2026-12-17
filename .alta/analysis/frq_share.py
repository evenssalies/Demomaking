import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert, find_peaks
a = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_wav.npy').astype(float)
sr = 22050
b = sosfiltfilt(butter(4, [60, 100], btype='bandpass', fs=sr, output='sos'), a)
hop = int(0.01 * sr)
e = np.abs(hilbert(b)); e = e[:len(e)//hop*hop].reshape(-1, hop).mean(1); t = np.arange(len(e)) * 0.01
pk, _ = find_peaks(e, height=0.3*np.percentile(e, 99), distance=30)
kick = t[pk]
k = int(0.01 * sr)
hp = sosfiltfilt(butter(4, 8000, btype='highpass', fs=sr, output='sos'), a)
env = np.convolve(np.abs(hilbert(hp)), np.ones(k) / k, mode='same')
on = env > 0.03
idx = np.where(on & ~np.roll(on, 1))[0]
out = []
for x in idx / sr:
    if not out or x - out[-1] >= 0.15: out.append(x)
out = np.array(out)
def share(lo, hi, win=0.04):
    s = out[(out >= lo) & (out < hi)]
    near = [np.min(np.abs(kick - x)) <= win for x in s]
    return len(s), round(float(np.mean(near)), 2) if len(s) else None
print('drums 20-45 s: crossings, share within 40 ms of a kick:', share(20, 45))
print('drums 70-175 s:', share(70, 175))
print('quiet 0-19 s:', share(0, 19))
print('kick hits 20-45 s:', int(((kick >= 20) & (kick < 45)).sum()), ' per s', round(float(((kick >= 20) & (kick < 45)).sum()/25), 2))
