import numpy as np
from math import *
import matplotlib.pyplot as plt

def signal(x):
    return 1.0 + sin(2.0*pi*x) + 2.0 * cos(4.0*pi*x) + 0.5 * cos(6.0*pi*x)

f = 100.0
T = 0.02
n = 50

fp = open('data.csv', 'w', encoding='utf-8')

t = np.linspace(0, T, n)
u = [0] * n

fp.write('t; u\n')
for i in range(n):
    u[i] = signal(f*t[i])
    fp.write('{0: f}; {1: f}\n'.format(t[i], u[i]))

fp.close()

uq1 = np.round(np.array(u)/1)*1
uq2 = np.round(np.array(u)/0.5)*0.5
uq3 = np.round(np.array(u)/0.25)*0.25

tc = np.linspace(0, T, n)
uc = [signal(f*tt) for tt in tc]

plt.figure()
plt.plot(tc, uc, label='Постоянный сигнал', color='tab:orange', lw=2)

plt.step(t, uq1, where='post', color='#000000', lw=1, label=f'дискр. дельта={1}')
plt.step(t, uq2, where='post', color='tab:red', lw=1, label=f'дискр. дельта={0.5}')
plt.step(t, uq3, where='post', color='tab:green', lw=1, label=f'дискр. дельта={0.25}')

plt.legend()
plt.show()

