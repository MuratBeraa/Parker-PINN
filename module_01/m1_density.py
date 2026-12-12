import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(1, 215, 500)
rho = 5.0 / r**3

egim, kesisim = np.polyfit(np.log(r), np.log(rho), 1)
print("eğim:", egim, "kesişim:", kesisim, "e^kesişim:", np.exp(kesisim))

fig, ax = plt.subplots(1, 3, figsize=(14, 4))
ax[0].plot(r, rho);      ax[0].set_title("lineer")
ax[1].semilogy(r, rho);  ax[1].set_title("yarı-log (y log)")
ax[2].loglog(r, rho);    ax[2].set_title("log-log")
plt.tight_layout(); plt.savefig("m1_galeri.png", dpi=150)