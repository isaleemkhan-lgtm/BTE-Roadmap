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

plt.plot(x, c, marker="o")
plt.xlabel("Position across scaffold (mm)")
plt.ylabel("Oxygen concentration (fraction of surface)")
plt.ylim(-0.1,1.1)
plt.title("Scaffold oxygen at time zero")
plt.savefig("project15_time_zero.png")
plt.show()