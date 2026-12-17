import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 3)
f = lambda x: x ** 2
plt.plot(x, np.sin(x), label="sin")
plt.plot(x, np.cos(x), label="cos")
plt.legend()
plt.plot(x, f(x))
plt.savefig("deneme.png", dpi=150)

"""
plt.plot(x, y, "-")     # sadece çizgi (varsayılan)
plt.plot(x, y, "o")     # sadece noktalar
plt.plot(x, y, "o-")    # nokta + çizgi
plt.plot(x, y, "--")    # kesikli çizgi
plt.plot(x, y, ".")     # küçük noktalar

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2, 100)
seyrek = np.linspace(0, 2, 9)

plt.figure(figsize=(7, 4.5))
plt.plot(x, x**2, "-", label="x² (yoğun)")
plt.plot(seyrek, seyrek**2, "o-", label="x² (9 nokta)")
plt.plot(x, x**3, "--", label="x³")
plt.xlabel("x")
plt.ylabel("y")
plt.title("matplotlib denemesi")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig("deneme.png", dpi=150)
print("deneme.png yazıldı")
"""