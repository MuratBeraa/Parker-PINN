import numpy as np
import matplotlib.pyplot as plt

T0 = 100
t = np.linspace(0, 50, 51)

f_kahve_egim = lambda T: -0.1 * (T - 20)

T = T0
T_list = [T]
counter = 0
while counter < len(t) - 1:
    h = t[counter + 1] - t[counter]
    T = T + (f_kahve_egim(T) * h)
    T_list.append(T)
    counter = counter + 1


T_gercek = 20 + (T0 - 20) * np.exp(-0.1 * t)

        
plt.xlim(-5, 50)
plt.ylim(-30, 110)

plt.axhline(0, color="black", linewidth=1)
plt.axvline(0, color="black", linewidth=1)


plt.axhline(20, color="brown", linestyle="--", label="Denge (y = 20)")

plt.plot(t, T_gercek, color="green", linewidth=2, label="Gerçek çözüm")

plt.scatter(0, T, color="red", zorder=5, label=f"Başlangıç Sıcak ({T}°C)")
#plt.scatter(0, T_soguk, color="blue", zorder=5, label="Başlangıç Soğuk (-20°C)")

plt.grid(True)
plt.legend()

plt.plot(t, T_list, color="red", label="Euler Yaklaşımı")

plt.savefig("on_my_own.png", dpi=150)


f_kahve_egim = lambda T, t: -0.1 * (T - 20)
#print("a:", f_kahve_egim(x, 1))

#print(x)
#plt.plot(x, f_kahve_egim(x, 1))
#plt.savefig("on_my_own.png", dpi=150)

# ----------- THE CODE WRITTEN BY CLAUDE -----------
"""
import numpy as np
import matplotlib.pyplot as plt


def euler(f, x0, y0, h, n):
    xs = np.zeros(n + 1)
    ys = np.zeros(n + 1)
    xs[0] = x0
    ys[0] = y0
    for i in range(n):
        ys[i + 1] = ys[i] + h * f(xs[i], ys[i])
        xs[i + 1] = xs[i] + h
    return xs, ys


# --- Testler: elle hesapladığımız iki örnek ---
xs, ys = euler(lambda x, y: -y, 0.0, 1.0, 0.5, 2)
assert abs(ys[-1] - 0.25) < 1e-12

xs, ys = euler(lambda x, y: 2 * x, 0.0, 0.0, 0.5, 6)
assert abs(ys[-1] - 7.5) < 1e-12
print("testler geçti\n")


# --- Hata taraması ---
gercek = np.exp(-2)
print(f"dy/dx = -y, y(0)=1, x=2'de gerçek değer = {gercek:.12f}\n")

onceki = None
for h in [0.5, 0.1, 0.01, 0.001, 0.0001]:
    n = int(round(2 / h))
    _, ys = euler(lambda x, y: -y, 0.0, 1.0, h, n)
    hata = abs(ys[-1] - gercek)
    oran = "" if onceki is None else f"   (önceki/bu = {onceki/hata:.2f})"
    print(f"h={h:<8g} n={n:<7d} sonuc={ys[-1]:.10f}  hata={hata:.3e}{oran}")
    onceki = hata


# --- Grafik ---
xg = np.linspace(0, 2, 300)
x1, y1 = euler(lambda x, y: -y, 0.0, 1.0, 0.5, 4)
x2, y2 = euler(lambda x, y: -y, 0.0, 1.0, 0.05, 40)

plt.figure(figsize=(7, 4.5))
plt.plot(xg, np.exp(-xg), "-", color="tab:green", linewidth=2, label="gerçek  e^(-x)")
plt.plot(x1, y1, "o-", color="tab:red", markersize=5, label="Euler  h = 0.5")
plt.plot(x2, y2, ".-", color="tab:orange", markersize=4, label="Euler  h = 0.05")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Euler: adım boyu küçüldükçe gerçek çözüme yaklaşma")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig("m5_euler.png", dpi=150)
"""