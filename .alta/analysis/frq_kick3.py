import numpy as np
kicks = np.load(r'C:\Users\82128\AppData\Local\Temp\frq_kicks.npy')
def first_after(x):
    return float(kicks[kicks >= x][0])
def last_before(x):
    return float(kicks[kicks < x][-1])
print('drums start ~11 s: first hit after 10.5 =', round(first_after(10.5), 2))
print('drums stop ~46 s: last hit before 46.5 =', round(last_before(46.5), 2))
print('drums start ~70 s: first hit after 69 =', round(first_after(69), 2))
print('drums stop ~172 s: last hit before 172.5 =', round(last_before(172.5), 2))
