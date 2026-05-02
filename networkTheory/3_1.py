import numpy as np
from math import sin, cos, pi
import matplotlib.pyplot as plt

# =========================
# Гармонические сигналы
# =========================
def signal1(x):
    return (
        sin(2*pi*10*x) +
        0.6*sin(2*pi*20*x) +
        0.3*sin(2*pi*30*x) +
        0.2*cos(2*pi*40*x)
    )

def signal2(x):
    return (
        1.2*cos(2*pi*8*x) +
        0.7*sin(2*pi*16*x) +
        0.5*cos(2*pi*24*x) +
        0.3*sin(2*pi*32*x) +
        0.2*cos(2*pi*40*x)
    )

def signal3(x):
    return (
        sin(2*pi*5*x) +
        sin(2*pi*10*x) +
        0.8*sin(2*pi*15*x) +
        0.5*cos(2*pi*25*x) +
        0.3*sin(2*pi*35*x) +
        0.2*cos(2*pi*45*x)
    )

# =========================
# ДПФ
# =========================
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

# =========================
# ОДПФ
# =========================
def idft(data):
    n = len(data)
    signal = [0+0j] * n
    coef = 2.0 / n
    arg = pi * coef
    for j in range(n):
        signal[j] = 0.0 + 0.0j
        for i in range(n):
            signal[j] += data[i] * (cos(arg*i*j) + sin(arg*i*j)*1j)
    return np.array(signal, dtype=complex) / n

# =========================
# Параметры дискретизации
# =========================
T = 1.0              # сек
n = 1024             # число отсчётов
fs = n / T           # 1024 Гц

# max частота = 45 Гц -> fs >> 2*45, Котельников ✔️

t = np.linspace(0, T, n)

signals = [signal1, signal2, signal3]
names = ["Signal 1", "Signal 2", "Signal 3"]

# =========================
# Расчёты
# =========================
for sig, name in zip(signals, names):
    u = [sig(ti) for ti in t]

    print(f"Computing for {name}")

    spec_dft = dft(u)
    spec_fft = np.fft.fft(u)

    sig_dft = idft(spec_dft)
    sig_fft = np.fft.ifft(spec_fft)

    freq = np.fft.fftfreq(n, T/n)

    # ===== Time domain =====
    plt.figure()
    plt.plot(t, u, label='Original')
    plt.plot(t, sig_dft.real, '--', label='IDFT')
    plt.plot(t, sig_fft.real, ':', label='IFFT')
    plt.title(name)
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.legend(loc='best')
    plt.grid()
    plt.show()

    # ===== Frequency domain =====
    plt.figure()
    plt.plot(freq[0:n//2],
             (np.hypot(spec_dft.real, spec_dft.imag)/n*2.0)[0:n//2],
             label='DFT')
    plt.plot(freq[0:n//2],
             (np.hypot(spec_fft.real, spec_fft.imag)/n*2.0)[0:n//2],
             '--',
             label='FFT')
    plt.xlim(0, 100)
    plt.title("Amplitude Spectrum")
    plt.xlabel("Frequency, Hz")
    plt.ylabel("Amplitude")
    plt.legend(loc='best')
    plt.grid()
    plt.show()
