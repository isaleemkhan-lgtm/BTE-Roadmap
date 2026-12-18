import matplotlib.pyplot as plt
import numpy as np

L = 1.0    # scaffold thickness in mm
N = 51     # number of sensors along rod

x = np.linspace(0, L, N)
dx = L/(N-1)
print(f"Spacing between sensors: {dx} mm")

D = 2e-3              # oxygen diffusivity in mm²/s
dt = 0.1           # length of one tick in seconds  (try 1.0, 2.5, 3.0, 5.0)
r = D * dt / dx**2    # fraction that flows per tick
print(f"r = {r}")

dt_max = 0.5 * dx**2 / D
print(f"Largest stable dt: {dt_max} s")

if r > 0.5:
    print("WARNING: r > 0.5, simulation will be unstable. Reduce dt.")

c = np.zeros(N)
c[0] = 1.0
c[-1] = 1.0

total_time = 60                    # P19: seconds to simulate
n_steps = int(total_time / dt)     # P19: ticks needed to cover that time
print(f"Running {n_steps} ticks of {dt} s")   # P19: optional, handy check

c_start = c.copy()
for step in range(n_steps):
    c_new = c.copy()
    for i in range(1, N-1):
        c_new[i] = c[i] + r * (c[i-1] - 2*c[i] + c[i+1])
    c = c_new

print(f"After {total_time} seconds: {c}")
print(f"Highest reading: {c.max()}, lowest reading: {c.min()}")  

plt.plot(x, c_start, marker="o", label="Start")
plt.plot(x, c, marker="o", label=f"After {total_time} s, r = {r:.2f}")   
plt.legend()
plt.xlabel("Position across scaffold (mm)")
plt.ylabel("Oxygen concentration (fraction of surface)")
# plt.ylim(-0.1, 1.1)              
plt.title("Stability test")        
plt.savefig("project19_stability.png")   
plt.show()