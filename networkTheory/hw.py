import numpy as np
import matplotlib.pyplot as plt
from scipy.fftpack import fft, fftfreq
from tqdm import tqdm
from numba import njit

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

fl = 24
fh = 5 * (24 + 1)
f0 = 0.5 * (fh + fl)
Z0_f0 = 10 * 24

# Параметры сигнала
signal_type = 'BB' # Тип сигнала: 'HF' (ВЧ), 'LF' (НЧ), 'TWO' (НЧ+ВЧ), 'BB' (ШП)
fc = 0.95 * fh
G = 0
K0 = 0.1
KN = 0.1
Nc = 20
Tc = 2
A0 = 1.0
AN = 0.0                

# Временные рамки импульса
Start = 0.1 * Tc
Stop = 0.3 * Tc
fwFront = 0.01 * Tc      # Длительность переднего фронта (для НЧ)
bwFront = 0.01 * Tc      # Длительность заднего фронта (для НЧ)

# Параметры решателя дифференциальных уравнений
num = 15000              # Количество временных отсчетов
dt = Tc / num            # Шаг интегрирования
dpp = Nc                 # Количество внутренних итераций метода Эйлера

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

pi = np.pi
C1 = (fh - fl) / (4 * pi * Z0_f0 * fh * fl)
C2 = 1 / (pi * Z0_f0 * (fh - fl))
L = Z0_f0 / (pi * (fh - fl))

@njit()
def d_harm_signal(t):
    if Start <= t <= Stop:
        return 2.0 * pi * fc * np.cos(2.0 * pi * fc * t)
    return 0

@njit()
def d_LFimpulse(t):
    if Start <= t < Start + fwFront:
        return 1 / fwFront
    elif Stop - bwFront <= t < Stop:
        return -1 / bwFront
    return 0

@njit()
def d_TWOimpulses(t):
    if Start <= t < Start + fwFront:
        return 1 / fwFront
    elif Start + fwFront <= t < Stop - bwFront:
        return 0.1 * 2.0 * pi * fc * np.cos(2.0 * pi * fc * t)
    elif Stop - bwFront <= t < Stop:
        return -1 / bwFront
    return 0

@njit()
def d_BBsignal(t):
    ddt = 1 / (fh * 0.95 - fl * 1.2)
    fc1 = (fh * 0.95 + fl * 1.2) / 2
    T = Tc
    gaussian = np.exp(-((T / 2 - t)**2) / (2 * ddt**2))
    carrier = np.sin(2 * np.pi * fc1 * t)
    dgaussian_dt = gaussian * ((T / 2 - t) / ddt**2)
    dcarrier_dt = 2 * np.pi * fc1 * np.cos(2 * np.pi * fc1 * t)
    return dgaussian_dt * carrier + gaussian * dcarrier_dt

@njit()
def d_signal(t):
    if signal_type == 'HF': return d_harm_signal(t)
    if signal_type == 'LF': return d_LFimpulse(t)
    if signal_type == 'TWO': return d_TWOimpulses(t)
    if signal_type == 'BB': return d_BBsignal(t)
    return 0

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

time = np.zeros(num)
Vs = np.zeros((num, Nc + 1))

print(f"--- Начало симуляции. Вариант: {24} ---")
print(f"fl={fl} Гц, fh={fh} Гц, f0={f0} Гц, Z0={Z0_f0} Ом")
print("Решатель запущен, ожидайте завершения...")

@njit()
def simulate(Vs, time):

    aU = np.zeros(Nc)
    dU = np.zeros(Nc)
    aV = np.zeros(Nc + 1)
    dV = np.zeros(Nc + 1)

    Vinp = np.zeros(num)
    Vout = np.zeros(num)

    for it in range(num):
        time[it] = dt * it
        
        for i in range(dpp):
            dV[0] += (1.0 / (L * C1) * (aV[1] - aV[0] + aU[0]) + 1.0 / (Z0_f0 * K0 * C1) * (A0 * d_signal(time[it]) - dV[0])) * dt / dpp
            
            for ic in range(Nc):
                dU[ic] += (1.0 / (L * C2) * (aV[ic] - aV[ic+1] - aU[ic]) - G / C2 * dU[ic]) * dt / dpp
                if ic == 0: continue
                dV[ic] += (0.5 / (L * C1) * (aV[ic-1] - 2.0 * aV[ic] + aV[ic+1] + aU[ic] - aU[ic-1])) * dt / dpp
                
            dV[Nc] += (1.0 / (L * C1) * (aV[Nc-1] - aV[Nc] - aU[Nc-1]) + 1.0 / (Z0_f0 * KN * C1) * (AN * d_signal(time[it]) - dV[Nc])) * dt / dpp

            for ic in range(Nc):
                aV[ic] += dV[ic] * dt / dpp
                aU[ic] += dU[ic] * dt / dpp
            aV[Nc] += dV[Nc] * dt / dpp

        for ic in range(Nc + 1):
            Vs[it][ic] = aV[ic]
            
        Vinp[it] = aV[0]
        Vout[it] = aV[Nc]

    return Vinp, Vout

Vinp, Vout = simulate(Vs, time)

print("Симуляция завершена. Расчет спектров и характеристик...")

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# Спектр
freqs = fftfreq(num, d=dt)[:num//2]
Vinp_f = 2.0 / num * np.abs(fft(Vinp)[:num//2])
Vout_f = 2.0 / num * np.abs(fft(Vout)[:num//2])

# Аналитические характеристики Z(f) и фазы
f_arr = np.linspace(0.1, fh*1.5, 1000)
omega = 2 * pi * f_arr
Z1 = 1 / (1j * omega * C1)
Y2 = 1j * omega * C2 + 1 / (1j * omega * L) + G
gamma_cosh = 1 + (Z1 * Y2) / 2
# Фаза (ограничена от 0 до pi)
phase = np.arccos(np.clip(np.real(gamma_cosh), -1.0, 1.0))
# Волновое сопротивление
Zw = np.sqrt(Z1/Y2 + (Z1**2)/4)

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

fig = plt.figure(figsize=(14, 10))
plt.subplots_adjust(hspace=0.6, wspace=0.3)

# (а) U_вх(t)
ax1 = plt.subplot(3, 2, 1)
ax1.plot(time * 1e2, Vinp, color='cadetblue')
ax1.set_title('(а) - U_вх(t)')
ax1.set_xlabel('Время x 10^-2, сек.')
ax1.set_ylabel('U_вх, В')
ax1.grid(True, alpha=0.3)

# (б) U_вых(t)
ax2 = plt.subplot(3, 2, 2)
ax2.plot(time * 1e2, Vout, color='cadetblue')
ax2.set_title('(б) - U_вых(t)')
ax2.set_xlabel('Время x 10^-2, сек.')
ax2.set_ylabel('U_вых, В')
ax2.grid(True, alpha=0.3)

# (в) Спектр U_вх(f)
ax3 = plt.subplot(3, 2, 3)
ax3.plot(freqs / 100, Vinp_f, color='cadetblue')
ax3.set_xlim(0, fh * 1.5 / 100)
ax3.set_title('(в) - U_вх(f)')
ax3.set_xlabel('Частота x 10^2, Гц')
ax3.set_ylabel('U_вх, В')
ax3.grid(True, alpha=0.3)

# (г) Спектр U_вых(f)
ax4 = plt.subplot(3, 2, 4)
ax4.plot(freqs / 100, Vout_f, color='cadetblue')
ax4.set_xlim(0, fh * 1.5 / 100)
ax4.set_title('(г) - U_вых(f)')
ax4.set_xlabel('Частота x 10^2, Гц')
ax4.set_ylabel('U_вых, В')
ax4.grid(True, alpha=0.3)

# (д) Z0(f), ф(f)
ax5 = plt.subplot(3, 2, 5)
color = 'cadetblue'
ax5.plot(f_arr / 100, phase, color=color)
ax5.set_xlabel('Частота x 10^2, Гц')
ax5.set_ylabel('Ф, рад.', color=color)
ax5.tick_params(axis='y', labelcolor=color)

ax5_2 = ax5.twinx()
color2 = 'crimson'
ax5_2.plot(f_arr / 100, np.abs(Zw), color=color2, alpha=0.7)
ax5_2.set_ylabel('Z_0, Ом', color=color2)
ax5_2.tick_params(axis='y', labelcolor=color2)
ax5.set_title('(д) - Z_0(f), ф(f)')
ax5.grid(True, alpha=0.3)

# (е) Распределение напряжения вдоль линии
ax6 = plt.subplot(3, 2, 6)
# Выводим состояния в 5-6 разных моментов времени
time_snapshots = np.linspace(int(num*0.1), int(num*0.9), 5, dtype=int)
for idx in time_snapshots:
    ax6.plot(range(Nc + 1), Vs[idx, :], linestyle='--', alpha=0.8)
ax6.set_title('(е) - U_i')
ax6.set_xlabel('Номер ячейки (i)')
ax6.set_ylabel('U_i, В')
ax6.grid(True, alpha=0.3)

plt.show()