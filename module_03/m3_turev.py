import numpy as np

def forward_difference(f, x, h):
    return (f(x + h) - f(x)) / h

assert abs(forward_difference(lambda x: x**2, 3.0, 1e-6) - 6) < 1e-4
print("Forward Difference Have Pass the Test")

def central_difference(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)

assert abs(central_difference(lambda x: x**2, 3.0, 1e-6) - 6) < 1e-4
print("Central Difference Have Pass the Test")

def turev_machine(which_func, f, x, referans):
    for k in range(1,12):
        print(f"Forward Differencions {k}. Value")
        h = 10 ** -k
        forward_difference_value = forward_difference(f,x,h)
        err_rate_forward_difference = abs(forward_difference_value - referans)
        print(f"F(X) = {which_func}, Türev = {forward_difference_value}, Hata={err_rate_forward_difference:.3e}")
    
        print(f"Central Differencions {k}. Value")
        h = 10 ** -k
        central_difference_value = central_difference(f, x, h)
        err_rate_central_difference = abs(central_difference_value - referans)
        print(f"F(X) = {which_func}, Türev = {central_difference_value}, Hata={err_rate_central_difference:.3e}")

        min_err_rate = min(err_rate_forward_difference, err_rate_central_difference)
        if min_err_rate == err_rate_central_difference:
            print(f"The central difference's error is smaller than the forward difference's. Central Difference : {central_difference_value}, Forward Difference {forward_difference_value}")
        else:
            print(f"The forward difference's error is smaller than the central difference's. Central Difference : {central_difference_value}, Forward Difference {forward_difference_value}")


turev_machine("x²",  lambda x: x**2, 3.0, 6.0)
turev_machine("sin", np.sin,         1.0, np.cos(1.0))
turev_machine("exp", np.exp,         1.0, np.exp(1.0))
turev_machine("log", np.log,         2.0, 0.5)

# ----------- THE CODE WRITTEN BY CLAUDE -----------
"""print("THE RESULTS OBTAINED FROM THE CODE WRITTEN BY CLAUDE")

import numpy as np


def turev(f, x, h):
    return (f(x + h) - f(x)) / h


# Kendi kendini test: x²'nin x=3'teki türevi 6 olmalı
assert abs(turev(lambda x: x**2, 3.0, 1e-6) - 6) < 1e-4
print("test geçti")


def blok(isim, f, x, referans):
    print(f"\n=== {isim} için x={x}, gerçek türev = {referans}")
    for k in range(1, 10):
        h = 10.0 ** -k
        yaklasim = turev(f, x, h)
        hata = abs(yaklasim - referans)
        print(f"k={k}  h={h:.0e}  türev={yaklasim:.10f}  hata={hata:.3e}")


blok("x²",  lambda x: x**2, 3.0, 6.0)
blok("sin", np.sin,         1.0, np.cos(1.0))
blok("exp", np.exp,         1.0, np.exp(1.0))
blok("log", np.log,         2.0, 0.5)


# --- Keşif deneyleri ---
print("\n=== Keşif (h = 1e-8) ===")
h = 1e-8
print(f"turev(exp, 2.0) = {turev(np.exp, 2.0, h):.10f}    np.exp(2.0) = {np.exp(2.0):.10f}")
print(f"turev(exp, 0.0) = {turev(np.exp, 0.0, h):.10f}    np.exp(0.0) = {np.exp(0.0):.10f}")
print()
print(f"turev(log, 2.0) = {turev(np.log, 2.0, h):.10f}")
print(f"turev(log, 4.0) = {turev(np.log, 4.0, h):.10f}")
print(f"turev(log, 0.5) = {turev(np.log, 0.5, h):.10f}")
print()
print(f"turev(cos, 1.0) = {turev(np.cos, 1.0, h):.10f}    np.sin(1.0) = {np.sin(1.0):.10f}")
"""