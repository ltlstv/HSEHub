import numpy as np
from math import *
import matplotlib.pyplot as plt

def signal(x):
    return 1.0 + sin(2.0*pi*x) + 2.0 * cos(4.0*pi*x) + 0.5 * cos(6.0*pi*x)

f = 100.0  #частота сигнала
T = 0.04  #общий промежуток времени
n = 20 #число отсчетов
print(n/T)

fp = open('data.csv', 'w', encoding='utf-8')

t = np.linspace(0, T, n)
u = [0] * n

fp.write('t; u\n')
for i in range(n):
    u[i] = signal(f*t[i])
    fp.write('{0: f}; {1: f}\n'.format(t[i], u[i]))

fp.close()

# плотная сетка времени для оригинального (непрерывного) сигнала
tc = np.linspace(0, T, 2000)
uc = [signal(f*tt) for tt in tc]

plt.figure()
# оригинальный непрерывный сигнал
plt.plot(tc, uc, label='Original (continuous)', color='tab:blue', lw=2)
# дискретные выборки и ломанная между ними
plt.plot(t, u, '-', color='tab:green', label='Piecewise-linear (samples)')
plt.plot(t, u, 'o', color='tab:orange', label='Samples')
plt.vlines(t, 0, u, color='tab:orange', lw=1, alpha=0.8)

plt.xlabel('t, s')
plt.ylabel('u(t)')
plt.legend()
plt.grid(True)
plt.show()

