import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(1, 215, 500)   # R☉ cinsinden; 215 R☉ ≈ 1 AU
rho = 1.0 / r**2               # ρ0 = 1 (normalize), v sabit

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot(r, rho);   ax[0].set_title("Yoğunluk (doğrusal eksen)")
ax[1].loglog(r, rho); ax[1].set_title("Yoğunluk (log-log)")
for a in ax:
    a.set_xlabel("r (R☉)"); a.set_ylabel("ρ / ρ0")
plt.tight_layout(); plt.savefig("m0_density.png", dpi=150)