import numpy as np

def trapezoid(f, a, b, n):
    x_coordinate = np.linspace(a, b, n + 1)
    y_coordinate = f(x_coordinate)
    h = (b - a) / n
    area_of_trapezoids = ((y_coordinate[1:] + y_coordinate[:-1]) / 2) * h
    trapezoid_sum = area_of_trapezoids.sum()
    return trapezoid_sum
    

assert abs(trapezoid(lambda x: x**2, 0, 2, 1000) - 8/3) < 1e-5
print("x^2 passed the test")



# in third index please just write how many slice you want
slice_num = 10
slice_num_list = [10, 100, 1000, 10000, 100000]
for slice_num in slice_num_list:
    print(f"Trapezoidal sum results for n = {slice_num}")
    sonuc_1 = trapezoid(lambda x: 2*x , 0, 3, slice_num)
    sonuc_2 = trapezoid(lambda x: x**2, 0, 2, slice_num)
    sonuc_3 = trapezoid(np.sin        , 0, np.pi, slice_num)
    sonuc_4 = trapezoid(lambda x: 1/x , 1, 3, slice_num)
    print(sonuc_1,sonuc_2,sonuc_3,sonuc_4)

# ----------- THE CODE WRITTEN BY CLAUDE -----------
import numpy as np


def trapezoid(f, a, b, n):
    """f'nin [a,b] aralığındaki integraline n dilimli yamuk yaklaşımı.

    Yazım B: her yamuğun alanını ayrı hesaplar ve toplar.
    """
    x = np.linspace(a, b, n + 1)
    y = f(x)
    h = (b - a) / n
    return ((y[1:] + y[:-1]) / 2 * h).sum()


def trapezoid_agirlikli(f, a, b, n):
    """Aynı hesap, Yazım A: uçlar yarım ağırlık, ortadakiler tam."""
    x = np.linspace(a, b, n + 1)
    y = f(x)
    h = (b - a) / n
    return h * (y[0] / 2 + y[1:-1].sum() + y[-1] / 2)


# --- Testler ---
assert abs(trapezoid(lambda x: x**2, 0, 2, 1000) - 8 / 3) < 1e-5
print("yamuk kuralı testi geçti")

assert abs(trapezoid(np.sin, 0, np.pi, 100)
           - trapezoid_agirlikli(np.sin, 0, np.pi, 100)) < 1e-12
print("iki yazım uyuşuyor")


# --- Yakınsama taraması ---
testler = [
    ("2t",  lambda x: 2 * x,  0.0, 3.0,   9.0),
    ("x²",  lambda x: x**2,   0.0, 2.0,   8 / 3),
    ("sin", np.sin,           0.0, np.pi, 2.0),
    ("1/x", lambda x: 1 / x,  1.0, 3.0,   np.log(3)),
]

for isim, f, a, b, gercek in testler:
    print(f"\n=== {isim} [{a:.4g}, {b:.4g}], gerçek = {gercek:.12f}")
    onceki_hata = None
    for n in [10, 100, 1000, 10000, 100000]:
        sonuc = trapezoid(f, a, b, n)
        hata = abs(sonuc - gercek)
        oran = "" if onceki_hata is None or hata == 0 else f"  (önceki/bu = {onceki_hata/hata:.1f})"
        print(f"n={n:7d}  sonuc={sonuc:.12f}  hata={hata:.3e}{oran}")
        onceki_hata = hata