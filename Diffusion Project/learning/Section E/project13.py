import matplotlib.pyplot as plt

x_values = ["Year 1", "Year 2", "Year 3"]
y_values = [72, 76, 81]

plt.plot(x_values, y_values, marker="o")
plt.xlabel("Year")
plt.ylabel("Score %")
plt.ylim(0,100)
plt.title("Paper B results")
plt.savefig("Paper B results graph Years 1-3.png")
plt.show()