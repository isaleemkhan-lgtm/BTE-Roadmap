import matplotlib.pyplot as plt

x_values = ["Year 1", "Year 2", "Year 3"]
mine = {"B": [72, 76, 81], "C": [85, 74, 76], "D": [74, 75, 82]}
cohort = {"B": [62, 68, 65], "C": [66, 70, 67], "D": [70, 75, 70]}
colours = {"B": "tab:blue", "C": "tab:orange", "D":"tab:green"}

for paper, scores in mine.items():
    plt.plot(x_values, scores, marker="o", color=colours[paper], label=f"Paper {paper}")
    plt.plot(x_values, cohort[paper], linestyle= "--", color=colours[paper], label=f"Paper {paper} cohort")

plt.legend(loc="lower right")
plt.xlabel("Year")
plt.ylabel("Score %")
plt.ylim(0,100)
plt.title("All year results")
plt.savefig("all_papers.png")
plt.show()

