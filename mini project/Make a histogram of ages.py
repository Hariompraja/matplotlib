import matplotlib.pyplot as plt

ages = [22, 45, 34, 12, 67, 88, 90, 56, 37, 74]

plt.hist(ages, bins=10, edgecolor="black")

plt.xlabel("Age")
plt.ylabel("Number of Persons")
plt.title("Age Distribution")

plt.show()