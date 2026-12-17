import numpy as np
kicks = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_kicks.npy')
secs = np.arange(0, 183)
cnt = np.array([((kicks >= s) & (kicks < s + 1)).sum() for s in secs])
print('0-20 s  :', cnt[0:20].tolist())
print('20-50 s :', cnt[20:50].tolist())
print('45-75 s :', cnt[45:75].tolist())
print('65-100 s:', cnt[65:100].tolist())
print('160-182 :', cnt[160:182].tolist())
