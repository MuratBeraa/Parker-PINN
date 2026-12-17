import numpy as np
import matplotlib.pyplot as plt

T0 = 60
t = np.linspace(0, 50, 26)          # h = 2 olsun diye 51 yerine 26

f_kahve_egim = lambda T: -0.1 * (T - 20)

T = T0
T_list = [T]
counter = 0
while counter < len(t) - 1:
    h = t[counter + 1] - t[counter]          # +2 degil +1
    k1 = f_kahve_egim(T)                     # T0 degil T
    k2 = f_kahve_egim(T + (h/2) * k1)        # T0 degil T
    k3 = f_kahve_egim(T + (h/2) * k2)        # T0 degil T
    k4 = f_kahve_egim(T + (h) * k3)          # T0 degil T
    T_ort = (k1 + 2*k2 + 2*k3 + k4) / 6
    T = T + (T_ort * h)
    T_list.append(T)
    counter = counter + 1

print("ilk degerler:", [round(v, 5) for v in T_list[:4]])

T_gercek = 20 + (T0 - 20) * np.exp(-0.1 * t)
print("en buyuk hata:", max(abs(np.array(T_list) - T_gercek)))

plt.xlim(-5, 50)
plt.ylim(-30, 110)

plt.axhline(0, color="black", linewidth=1)
plt.axvline(0, color="black", linewidth=1)

plt.axhline(20, color="brown", linestyle="--", label="Denge (y = 20)")
plt.plot(t, T_gercek, color="green", linewidth=2, label="Gerçek çözüm")
plt.scatter(0, T_list[0], color="red", zorder=5, label=f"Başlangıç ({T0}°C)")

plt.grid(True)
plt.plot(t, T_list, "o-", color="red", markersize=4, label="RK4")
plt.legend()                                  # plot'tan SONRA

plt.savefig("Runge-Kutta_4.png", dpi=150)

# ----------- THE CODE WRITTEN BY CLAUDE -----------
"""
import numpy as np
import matplotlib.pyplot as plt


def euler(f, x0, y0, h, n):
    xs = np.zeros(n + 1)
    ys = np.zeros(n + 1)
    xs[0], ys[0] = x0, y0
    for i in range(n):
        ys[i + 1] = ys[i] + h * f(xs[i], ys[i])
        xs[i + 1] = xs[i] + h
    return xs, ys


def rk4(f, x0, y0, h, n):
    xs = np.zeros(n + 1)
    ys = np.zeros(n + 1)
    xs[0], ys[0] = x0, y0
    for i in range(n):
        x, y = xs[i], ys[i]
        k1 = f(x,         y)
        k2 = f(x + h / 2, y + h / 2 * k1)
        k3 = f(x + h / 2, y + h / 2 * k2)
        k4 = f(x + h,     y + h * k3)
        ys[i + 1] = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        xs[i + 1] = x + h
    return xs, ys


# --- Problem: soğumakta olan kahve ---
f_kahve = lambda t, T: -0.1 * (T - 20)
T_tam = lambda t, T0: 20 + (T0 - 20) * np.exp(-0.1 * t)

# --- Testler: elle hesapladığımız değerler ---
_, ys = euler(f_kahve, 0.0, 60.0, 2.0, 1)
assert abs(ys[-1] - 52.0) < 1e-12

_, ys = rk4(f_kahve, 0.0, 60.0, 2.0, 1)
assert abs(ys[-1] - 52.74933333) < 1e-7
print("testler geçti\n")


# --- Hata mertebesi taraması ---
T0, T_SON = 100.0, 10.0
gercek = T_tam(T_SON, T0)
print(f"t = {T_SON:g} için gerçek değer: {gercek:.9f}\n")
print(f"{'h':>7} {'Euler hata':>12} {'oran':>7} {'RK4 hata':>12} {'oran':>7}")

onceki_e = onceki_r = None
for h in [1.0, 0.5, 0.25, 0.125, 0.0625]:
    n = int(round(T_SON / h))
    _, ye = euler(f_kahve, 0.0, T0, h, n)
    _, yr = rk4(f_kahve, 0.0, T0, h, n)
    he, hr = abs(ye[-1] - gercek), abs(yr[-1] - gercek)
    oe = "-" if onceki_e is None else f"{onceki_e / he:.1f}"
    orr = "-" if onceki_r is None else f"{onceki_r / hr:.1f}"
    print(f"{h:>7g} {he:>12.3e} {oe:>7} {hr:>12.3e} {orr:>7}")
    onceki_e, onceki_r = he, hr


# --- Grafik ---
tg = np.linspace(0, 50, 400)
te, ye = euler(f_kahve, 0.0, T0, 5.0, 10)
tr, yr = rk4(f_kahve, 0.0, T0, 5.0, 10)

plt.figure(figsize=(8, 5))
plt.axhline(20, color="brown", linestyle="--", linewidth=1, label="Denge (T = 20)")
plt.plot(tg, T_tam(tg, T0), color="green", linewidth=2, label="Gerçek çözüm")
plt.plot(te, ye, "o-", color="tab:red", markersize=5, label="Euler (h = 5)")
plt.plot(tr, yr, "s-", color="tab:purple", markersize=5, label="RK4 (h = 5)")
plt.xlabel("t (dakika)")
plt.ylabel("T (°C)")
plt.title("Aynı adım boyu, iki yöntem")
plt.grid(True, alpha=0.3)
plt.legend()
plt.savefig("m5_euler_vs_rk4.png", dpi=150)
"""