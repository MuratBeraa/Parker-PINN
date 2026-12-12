import numpy as np, matplotlib.pyplot as plt

r = np.linspace(1, 30, 300)
kuvvet2 = 100 / r**2
kuvvet3 = 100 / r**3
ustel   = 100 * np.exp(-0.3 * r)

fig, ax = plt.subplots(1, 3, figsize=(15, 4))
for a, cizer, baslik in [(ax[0], "plot", "lineer"),
                         (ax[1], "semilogy", "yarı-log"),
                         (ax[2], "loglog", "log-log")]:
    getattr(a, cizer)(r, kuvvet2, label="100/r²")
    getattr(a, cizer)(r, kuvvet3, label="100/r³")
    getattr(a, cizer)(r, ustel,   label="100·e^(-0.3r)")
    a.set_title(baslik); a.legend()
plt.tight_layout(); plt.savefig("m1_neden_log.png", dpi=150)