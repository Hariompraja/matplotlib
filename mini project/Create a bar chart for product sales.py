# Create a bar chart for product sales

import matplotlib.pyplot as plt

products = ["Laptop", "Mobile", "Tablet", "Headphones", "Smartwatch"]
sales = [50, 80, 40, 60, 30]

plt.bar(products, sales)
plt.xlabel("Products")
plt.ylabel("Sales")
plt.title("product sales")

plt.show()