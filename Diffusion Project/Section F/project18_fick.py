import matplotlib.pyplot as plt
import numpy as np

L = 1.0 #scaffold thickness in mm
N = 11 #number of sensors along rod

x=np.linspace(0, L, N)
dx=L/(N-1)
print(f"Spacing between sensors: {dx} mm")

D = 2e-3              # NEW: oxygen diffusivity in mm²/s
dt = 1.0              # NEW: length of one tick in seconds
r = D * dt / dx**2    # NEW: fraction that flows per tick
print(f"r = {r}")

c=np.zeros(N)
c[0] = 1.0
c[-1] = 1.0

n_steps = 60
c_start= c.copy()
for step in range(n_steps):
    c_new = c.copy()
    for i in range(1, N-1):
        c_new[i]= c[i] + r*(c[i-1]-2*c[i]+c[i+1]) #Changed: real Fick rule
    c = c_new

total_time = n_steps * dt # NEW: ticks-> seconds
print(f"After {total_time} seconds: {c}")

plt.plot(x, c_start, marker="o", label= "Start")
plt.plot(x, c, marker="o", label= f"After {total_time} s") #Changed: label in seconds
plt.legend()
plt.xlabel("Position across scaffold (mm)")
plt.ylabel("Oxygen concentration (fraction of surface)")
plt.ylim(-0.1, 1.1)
plt.title("Oxygen diffusion (Fick's 2nd law)")
plt.savefig("project18_fick.png")
plt.show()