import numpy as np
from math import *
import matplotlib.pyplot as plt

def signal(x, popa = 0.5):
    if x - int(x) < popa:
        return 1.0
    return 0

#Дискретное преобразование Фурье
def dft(data):
    n = len(data)
    spectr = [0+0j] * n * 2
    coef = 2.0 / n
    arg = pi * coef
    for j in range(n):
        spectr[j] = 0.0 + 0.0j
        for i in range(n):
            spectr[j] += data[i] * (cos(arg*i*j) - sin(arg*i*j)*1j)
    return np.array(spectr, dtype=complex)

T = 10.0  #общий промежуток времени
n = 512  #число отсчетов

t = np.linspace(0, T, n)
u = [0] * n
for i in range(n):
    u[i] = signal(t[i])

print('Computing DFT...')
spec1 = dft(u)
print('Computing FFT...')
spec2 = np.fft.fft(u)
freq = np.fft.fftfreq(n, T/n)   #np.linspace(0, n/T, n)

plt.figure()
plt.plot(t, u, label='Pulse signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend(loc='best')
plt.show()

plt.figure()
plt.plot(freq[0:n//2], (np.hypot(spec1.real, spec1.imag)/n*2.0)[0:n//2], label='DFT')
plt.plot(freq[0:n//2], (np.hypot(spec2.real, spec2.imag)/n*2.0)[0:n//2], '-.', label='FFT')
plt.legend(loc='best')
plt.show()
