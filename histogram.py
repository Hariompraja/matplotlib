import matplotlib.pyplot as plt

marks = [1,2,3,4,5,6,7,8,9,10]

plt.hist(marks, bins=5, edgecolor='black') # bins is used for number of colums
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Marks distribution")


plt.show()