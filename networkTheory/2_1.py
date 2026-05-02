import numpy as np
from math import *
import matplotlib.pyplot as plt

def signal1(x):
    return 1.0 + sin(2.0*pi*x) + 2.0 * cos(4.0*pi*x) + 0.5 * cos(6.0*pi*x) + 1.5 * sin(7*pi*x)

def signal2(x):
    return 3.0 * cos(2.0*pi*x) + 2.0 * sin(3.0*pi*x) + 1.0 * cos(5.0*pi*x) + 0.5 * sin(8.0*pi*x)

def signal3(fx):
    return signal1(fx) + signal2(fx)



#Дискретное преобразование Фурье
def dft(data):
    n = len(data)
    spectr = [0+0j] * n * 1000
    coef = 2.0 / n
    arg = pi * coef
    for j in range(n):
        spectr[j] = 0.0 + 0.0j
        for i in range(n):
            spectr[j] += data[i] * (cos(arg*i*j) - sin(arg*i*j)*1j)
    return np.array(spectr, dtype=complex)

f = 1.0  #частота сигнала
T = 7.0  #общий промежуток времени
n = 512  #число отсчетов

t = np.linspace(0, T, n)

S1 = [0] * n
S2 = [0] * n
S3 = [0] * n

popa = [S1, S2, S3]

for i in range(n):
    S1[i] = signal1(t[i])
    S2[i] = signal2(t[i])
    S3[i] = signal3(t[i])


for idx, u in enumerate(popa, start=1):
    print('Computing DFT...')
    spec1 = dft(u)
    print('Computing FFT...')
    spec2 = np.fft.fft(u)
    freq = np.fft.fftfreq(n, T/n)   #np.linspace(0, n/T, n)
    plt.figure()
    plt.plot(t, u, label=f'Signal {idx}')
    plt.legend(loc='best')
    plt.show()

    plt.figure()
    plt.xlim(0, 10*f)
    plt.plot(freq[0:n//2], (np.hypot(spec1.real, spec1.imag)/n*2.0)[0:n//2], label='DFT')
    plt.plot(freq[0:n//2], (np.hypot(spec2.real, spec2.imag)/n*2.0)[0:n//2], '-.', label='FFT')
    plt.legend(loc='best')
    plt.show()
