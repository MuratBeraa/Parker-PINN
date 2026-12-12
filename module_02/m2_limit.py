import numpy as np

for k in range(1, 17):
    h = 10 ** -k
    print(f"k: {k}, h: {h}, sin(h)/h: {np.sin(h)/h}, (1-cos(h))/h^2: {(2 * (np.sin(h/2) ** 2)) / h ** 2}")

a = 0.5 - (0.4999999969612645)
b = (0.5000000413701854) - 0.5
print(a, b)
print(min(a,b))

"""
for k in range(1, 9):
    h = 10.0 ** -k
    deger = (1 - np.cos(h)) / h**2
    print(f"k={k}  hata={abs(deger - 0.5):.3e}")

    BU KOD YUKARDAKİ AMELE İŞLEMİNİN DÜZENLİ HALİDİR!
"""