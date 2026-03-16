import matplotlib.pyplot as plt

# Data
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
temperature = [28, 30, 31, 29, 27, 26, 28]

# Plot line chart
plt.plot(days, temperature, marker = "o")

# Labels and title
plt.xlabel("Days")
plt.ylabel("Temperature (°C)")
plt.title("Temperature over 7 Days")

# Show the plot
plt.show()