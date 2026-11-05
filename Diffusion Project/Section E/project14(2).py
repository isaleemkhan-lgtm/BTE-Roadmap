import matplotlib.pyplot as plt

x_values = ["Day 1", "Day 2", "Day 3"]
Heart_rate = {"Ali":[95, 88, 80], "Ben":[70, 72, 71], "Cara":[110, 100, 92]}
Target = {"Ali":[75, 75, 75], "Ben":[70, 70, 70], "Cara":[85, 85, 85]}
colour = {"Ali": "tab:blue", "Ben": "tab:orange", "Cara": "tab:green"}

for name, rate in Heart_rate.items():
    plt.plot(x_values, rate, marker= "o", color= colour[name], label= f"Heart rate {name}")
    plt.plot(x_values, Target[name], linestyle= "--", color= colour[name], label= f"Target heart rate {name}")

plt.legend(loc="lower right")
plt.xlabel("Day")
plt.ylabel("Heart rate")
plt.ylim(0,150)
plt.title("Patient heart rates")
plt.savefig("patient_heartrates.png")
plt.show()