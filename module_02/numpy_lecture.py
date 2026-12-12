import numpy as np

# -------------- ADDITION AND MULTIPLYING --------------
dizi = np.array([1, 2, 3])
dizi * 2         # array([2, 4, 6])    ← her elemanı çarptı
dizi + 10        # array([11, 12, 13])
a = np.array([10.0, 20.0, 30.0])
b = np.array([2.0, 4.0, 5.0])
a / b  

# -------------- ANOTHER WAY TO CREATE ARRAY --------------
np.arange(1, 5)          # array([1, 2, 3, 4])  ← 5 dahil değil

# -------------- SINUS, EXPONANTIAL, LOG --------------
trıgo_array = np.array([90.0, 10.0])
sinx = np.sin(trıgo_array)      # her elemanın sinüsü
exponantielx = np.exp(trıgo_array)      # her elemanın e üssü
logx = np.log(trıgo_array) 

print(sinx)
print(exponantielx)
print(logx)
print(np.sin(30))


print(np.log(np.e))    # 1.0
print(np.log10(1000))

np.sin(np.pi/6)          # 0.49999999999999994
np.sin(np.deg2rad(30))   # aynı sonuç, daha okunaklı
np.rad2deg(np.pi)        # 180.0

# -------------- FUNCTION WITH LAMBDA --------------
kare = lambda x: x**2

print(kare(3))

# -------------- VALIDATION --------------
assert 2 + 2 == 4           # sessizce geçer
assert 2 + 2 == 5           # AssertionError fırlatır

#assert abs(sonuc - beklenen) < 1e-4