import matplotlib.pyplot as plt

names = ["hariom", "tarun", "venkates"]
marks = [80, 90, 95]

plt.bar(names, marks)
plt.xlabel("Student")
plt.ylabel("Marks")
plt.title("Students Marks Graph")
plt.show()