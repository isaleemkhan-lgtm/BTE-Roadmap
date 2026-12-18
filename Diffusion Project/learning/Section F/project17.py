import matplotlib.pyplot as plt
import numpy as np

L = 1.0 #scaffold thickness in mm
N = 11  #number of sensors along rod'

x = np.linspace(0, L, N)
print(x)
dx = L/(N-1)
print(f"Spacing between sensors: {dx} mm")
print(f"Check:{x[1] - x[0]}")

c=np.zeros(N)
c[0] = 1.0
c[-1] = 1.0
print(c)
print(len(c))

n_steps=200
c_start = c.copy()
for step in range(n_steps):
    c_new=c.copy()
    for i in range(1, N-1):
        c_new[i] = (c[i-1]+c[i]+c[i+1])/3
    c = c_new
print(f"After {n_steps} ticks:{c}")

plt.plot(x, c_start, marker="o", label="Start")
plt.plot(x, c, marker="o", label=f"After {n_steps} ticks")
plt.legend()
plt.xlabel("Position across scaffold (mm)")
plt.ylabel("Oxygen concentration (fraction of surface)")
plt.ylim(-0.1,1.1)
plt.title("Scaffold oxygen")
plt.savefig("project17_time_steps.png")
plt.show()