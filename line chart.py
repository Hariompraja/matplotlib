import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]


plt.xlabel("days")
plt.ylabel("sales")

plt.title("sales over days")

plt.plot(x,y)
plt.show()