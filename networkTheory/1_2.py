import numpy as np
from math import *
import matplotlib.pyplot as plt

def signal(x):
    return 1.0 + sin(2.0*pi*x) + 2.0 * cos(4.0*pi*x) + 0.5 * cos(6.0*pi*x)

f = 100.0  #частота сигнала
T = 0.01  #общий промежуток времени
n = 2000 #число отсчетов
print(n/T)

fp = open('data.csv', 'w', encoding='utf-8')

t = np.linspace(0, T, n)
u = [0] * n

fp.write('t; u\n')
for i in range(n):
    u[i] = signal(f*t[i])
    fp.write('{0: f}; {1: f}\n'.format(t[i], u[i]))

fp.close()

# функция квантования по уровню (округление к ближайшему уровню шагом delta)
def quantize_levels(arr, delta):
    a = np.array(arr)
    return np.round(a / delta) * delta

# примеры шагов квантования (можем поменять на другие значения)
delta1 = 1
delta2 = 0.5
delta3 = 0.2

# квантованные значения для выборок
uq1 = quantize_levels(u, delta1)
uq2 = quantize_levels(u, delta2)
uq3 = quantize_levels(u, delta3)

# плотная сетка времени для оригинального (непрерывного) сигнала
tc = np.linspace(0, T, 2000)
uc = [signal(f*tt) for tt in tc]

plt.figure()
# оригинальный непрерывный сигнал
plt.plot(tc, uc, label='Original (continuous)', color='tab:blue', lw=2)
# дискретные выборки и ломанная между ними
plt.plot(t, u, '-', color='tab:green', label='Piecewise-linear (samples)')



# ступенчатые (по уровню) сигналы квантования
plt.step(t, uq1, where='post', color='tab:red', lw=1.5, label=f'Quantized Δ={delta1}')
plt.step(t, uq2, where='post', color='tab:purple', lw=1.2, label=f'Quantized Δ={delta2}')
plt.step(t, uq3, where='post', color='tab:brown', lw=1, label=f'Quantized Δ={delta3}')

plt.xlabel('t, s')
plt.ylabel('u(t)')
plt.legend()
plt.grid(True)
plt.show()

