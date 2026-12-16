import numpy as np
import matplotlib.pyplot as plt

Vm = np.array([31.26637942, 37.86210189, 42.62230737,
               46.74205902, 50.24034525, 53.918799])
Vm_err = np.array([0.04224412389, 0.04883392571, 0.05115168188, 
                0.0523314073, 0.05344645969, 0.05532886814])
x1 = np.array([0.6380066692, 0.7851164001, 0.8606853559,
               0.911796702, 0.9467948511, 0.9775339613])

# Volums molars purs (cm^3/mol): 1 = àcid acètic, 2 = aigua
V1p = 60.05 / 1.049
V2p = 18.015 / 0.997

fig, ax = plt.subplots(figsize=(7, 5))
ax.errorbar(x1, Vm, yerr=Vm_err, color="red", linewidth=1.5, markersize=12, 
            markeredgewidth=1.5, capsize=3, label="Experimental")

xs = np.linspace(0, 1, 100)
ax.plot(xs, xs*V1p + (1-xs)*V2p, "b--", label="Dissolució ideal")

ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$V_m$ (cm$^3$/mol)")
ax.set_xlim(x1[0]-0.005, x1[-1]+0.005)
ax.set_ylim(Vm[0]-0.5, Vm[-1]+2.5)
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.savefig("GraficsP6/Vm_vs_x1.png", dpi=300)
#plt.show()



fig, ax = plt.subplots(figsize=(7, 5))
dVm = np.array([-12.04630222, -11.27114691, -9.500914842, 
                -7.403442895, -5.289899033, -2.827673842])
dVm_err = np.array([0.06347971712, 0.07014989524, 0.0731398622, 
                    0.07519086371, 0.07700616551, 0.07938640707])


errors = []
for A in np.linspace(0.001, 1, 1000):
        b, a = np.polyfit(x1, np.log(dVm-dVm[0]+A), 1)
        fit = np.exp(a + b * x1)+dVm[0]-A
        errors.append(np.sum(((dVm - fit)/dVm_err)**2))
A = np.linspace(0.001, 1, 1000)[np.argmin(errors)]

(b, a), cov = np.polyfit(x1, np.log(dVm - dVm[0] + A), 1, cov=True)
b_err, a_err = np.sqrt(np.diag(cov))   # ordre: pendent (b), ordenada (a)
fit = np.exp(a + b*xs) + dVm[0] - A

print(f"b = {b:.3f} ± {b_err:.3f}")
print(f"a = {np.exp(a):.7f} ± {a*np.exp(a)*a_err:.7f}")

ax.errorbar(x1, dVm, yerr=dVm_err, color="red", linewidth=1.5, markersize=12, 
            markeredgewidth=1.5, capsize=3, label="Experimental")
c = dVm[0] - A
ax.plot(xs, fit, linestyle="--", color="crimson", alpha=0.5,
        label=rf"Ajust: ${c:.3f}+{np.exp(a):.3g}\,e^{{{b:.3f}x_1}}$")
ax.hlines(0, x1[0]-0.005, x1[-1]+0.005, label="Teòric", linestyle="--")


ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$\Delta V_m$ (cm$^3$/mol)")
ax.set_xlim(x1[0]-0.005, x1[-1]+0.005)
ax.set_ylim(dVm[0]-0.5, 0.5)
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.savefig("GraficsP6/dVm_vs_x1.png", dpi=300)
#plt.show()




fig, ax = plt.subplots(figsize=(7, 5))
V1 = np.array([46.6, 49.2, 52.2, 55, 56.3, 57.1])
V1_err = np.array([2.2, 6.2, 9.1, 10, 8.7, 5.1])

V2 = np.array([4.3, -3, -16, -0.04e3, -0.06e3, -0.08e3])
V2_err = np.array([3.8, 22, 56, 0.10e3, 0.16e3, 0.22e3])

ax.errorbar(
    x1, V1, yerr=V1_err,
    fmt="o", ms=4, color="tab:blue",
    ecolor="tab:blue", elinewidth=0.8, capsize=2, capthick=0.8,
    label="Volum molar de l'àcid acètic",
)


plt.plot(x1, V1, linestyle="--", alpha=0.4, color="cyan")

ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$Volum molar de l'àcid acètic$ (cm$^3$/mol)")

ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("GraficsP6/parcialV1.png", dpi=300)
plt.show()


fig, ax = plt.subplots(figsize=(7, 5))
ax.errorbar(
    x1, V2, yerr=V2_err,
    fmt="s", ms=4, color="tab:red",
    ecolor="tab:red", elinewidth=0.8, capsize=2, capthick=0.8,
    label="Volum molar de l'aigua",
)
plt.plot(x1, V2, linestyle="--", alpha=0.4, color="crimson")
ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$Volum molar de l'aigua$ (cm$^3$/mol)")

ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("GraficsP6/parcialV2.png", dpi=300)
plt.show()