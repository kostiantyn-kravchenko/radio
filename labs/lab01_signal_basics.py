import numpy as np
import matplotlib.pyplot as plt

# Базові параметри сигналу
Fs = 1000          # частота дискретизації, Гц
T = 1/Fs
t = np.arange(0, 1, T)   # 1 секунда сигналу
f = 5              # частота синусоїди, Гц
A = 1              # амплітуда

# Формуємо сигнал
signal = A * np.sin(2 * np.pi * f * t)

import numpy as np
import matplotlib.pyplot as plt

Fs = 1000
T = 1/Fs
t = np.arange(0, 1, T)
f = 5
A = 1
signal = A * np.sin(2 * np.pi * f * t)

plt.plot(t, signal)
plt.title(f"Синусоїда: f = {f} Гц, A = {A}")
plt.xlabel("Час (с)")
plt.ylabel("Амплітуда")
plt.grid(True)
plt.show()