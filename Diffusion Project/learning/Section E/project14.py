import matplotlib.pyplot as plt

x_values = ["Year 1", "Year 2", "Year 3"]
y_values_B = [72, 76, 81]
y_values_C = [85, 74, 76]
y_values_D = [74, 75, 82]
y_values_cohortB = [62, 68, 65]
y_values_cohortC = [66, 70, 67]
y_values_cohortD = [70, 75, 70]

plt.plot(x_values, y_values_B, marker="o", color="tab:blue", label= "Paper B")
plt.plot(x_values, y_values_C, marker="o", color="tab:orange", label= "Paper C")
plt.plot(x_values, y_values_D, marker="o", color="tab:green", label= "Paper D")

plt.plot(x_values, y_values_cohortB, linestyle="--", color="tab:blue", label= "Paper B cohort")
plt.plot(x_values, y_values_cohortC, linestyle="--", color="tab:orange", label= "Paper C cohort")
plt.plot(x_values, y_values_cohortD, linestyle="--", color="tab:green", label= "Paper D cohort")

plt.legend(loc="lower right")
plt.xlabel("Year")
plt.ylabel("Score %")
plt.ylim(0,100)
plt.title("All year results")
plt.savefig("all_papers.png")
plt.show()