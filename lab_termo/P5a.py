import numpy as np
from matplotlib import pyplot as plt

d150 = np.array([2.71, 2.54, 2.65, 2.28, 2.09, 2.35, 2.46, 2.18, 2.6, 2.37, 2.49, 2.34, 2.59, 2.62, 2.39, 2.51, 2.37, 2.43, 2.63, 3.52, 3.18, 2.94, 2.78, 2.59, 2.86, 2.59, 1.97, 2.19, 2.89, 2.45, 2.55, 2.71, 2.33, 2.55, 2.61, 2.46, 2.58, 2.91, 2.05, 2.32, 2.27, 2.31, 2.63, 2.78, 3.03, 2.24, 2.4, 2.19, 2.41])

d170 = np.array([3.18, 3.81, 4.12, 3.14, 3.11, 2.79, 3.39, 3.31, 3.35, 2.89, 3.37, 3.45, 2.73, 3.32, 3.23, 2.33, 3.03, 3.52, 2.81, 3.48, 3.44, 3.63, 4.08, 3.51, 3.21, 3.65, 3.67, 3.74, 3.41, 4.04, 3.7, 3.9, 4.11, 3.41, 3.14, 3.76, 3.76, 3.52, 3.51, 3.72, 3.28, 3.16, 3.1, 3.34, 3.93, 3.74, 3.23, 3.15, 4.12])


bins = np.linspace(min(d150.min(), d170.min()), max(d150.max(), d170.max()), 16)

fig, ax = plt.subplots(figsize=(8, 5))

ax.hist(d150, bins=bins, color="blue", alpha=0.5, edgecolor="darkblue",
        linewidth=1.2, label="Plàstic reescalfat a 150ºC")
ax.hist(d170, bins=bins, color="red", alpha=0.5, edgecolor="darkred",
        linewidth=1.2, label="Plàstic reescalfat a 170ºC")

ax.set_xlabel("Tamany de les esferulites")
ax.set_ylabel("Densitat d'esferulites amb aquest tamany")

plt.vlines([np.mean(d150), np.mean(d170)], 0, 12, linestyle="--", color="crimson", alpha=0.8)

ax.grid(True, linestyle="--", alpha=0.6)
ax.set_axisbelow(True)  # la quadrícula queda per darrere de les barres
ax.legend(loc="best")

plt.tight_layout()
plt.savefig("GraficsP5a/graf", dpi=300)
plt.show()