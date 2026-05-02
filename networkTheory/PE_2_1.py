import numpy as np
from math import *
import matplotlib.pyplot as plt

def signal1(x):
    return 1.0 + sin(2.0*pi*x) + 2.0 * cos(4.0*pi*x) + 0.5 * cos(6.0*pi*x) + 1.5 * sin(7*pi*x)
def signal2(x):
    return 3.0 * cos(2.0*pi*x) + 0.5 * sin(4.0*pi*x)
def signal3(x):
    return 1.0 + sin(2.0*pi*x) + 2.0 * cos(4.0*pi*x) + 0.5 * cos(6.0*pi*x) + 1.5 * sin(7*pi*x) + 3.0 * cos(2.0*pi*x) + 0.5 * sin(4.0*pi*x)

#Дискретное преобразование Фурье
def dft(data):
    n = len(data)
    spectr = [0+0j] * n
    coef = 2.0 / n
    arg = pi * coef
    for j in range(n):
        spectr[j] = 0.0 + 0.0j
        for i in range(n):
            spectr[j] += data[i] * (cos(arg*i*j) - sin(arg*i*j)*1j)
    return np.array(spectr, dtype=complex)

f = 1
T = 7
n = 512

t = np.linspace(0, T, n)
u1 = [0] * n
u2 = [0] * n
u3 = [0] * n
for i in range(n):
    u1[i] = signal1(f*t[i])
    u2[i] = signal2(f*t[i])
    u3[i] = signal3(f*t[i])

spec1_1 = dft(u1)
spec2_1 = np.fft.fft(u1)
freq = np.fft.fftfreq(n, T/n)   #np.linspace(0, n/T, n)
plt.figure()
plt.plot(t, u1)
plt.show()

plt.figure()
plt.xlim(0, 10*f)
plt.plot(freq[0:n//2], (np.hypot(spec1_1.real, spec1_1.imag)/n*2.0)[0:n//2], label='ДПФ')
plt.plot(freq[0:n//2], (np.hypot(spec2_1.real, spec2_1.imag)/n*2.0)[0:n//2], '-.', label='БПФ')
plt.legend(loc='best')
plt.show()

spec1_2 = dft(u2)
spec2_2 = np.fft.fft(u2)
freq = np.fft.fftfreq(n, T/n)   #np.linspace(0, n/T, n)
plt.figure()
plt.plot(t, u2)
plt.show()

plt.figure()
plt.xlim(0, 10*f)
plt.plot(freq[0:n//2], (np.hypot(spec1_2.real, spec1_2.imag)/n*2.0)[0:n//2], label='ДПФ')
plt.plot(freq[0:n//2], (np.hypot(spec2_2.real, spec2_2.imag)/n*2.0)[0:n//2], '-.', label='БПФ')
plt.legend(loc='best')
plt.show()

spec1_3 = dft(u3)
spec2_3 = np.fft.fft(u3)
freq = np.fft.fftfreq(n, T/n)   #np.linspace(0, n/T, n)
plt.figure()
plt.plot(t, u3)
plt.show()

plt.figure()
plt.xlim(0, 10*f)
plt.plot(freq[0:n//2], (np.hypot(spec1_3.real, spec1_3.imag)/n*2.0)[0:n//2], label='ДПФ')
plt.plot(freq[0:n//2], (np.hypot(spec2_3.real, spec2_3.imag)/n*2.0)[0:n//2], '-.', label='БПФ')
plt.legend(loc='best')
plt.show()
