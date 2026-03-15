import matplotlib.pyplot as plt

x = [6.25, 7.35, 8.5, 9.25, 10.75]
y = [115, 121, 129, 136, 140]

x_sum = sum(x)
y_sum = sum(y)

x_mean = x_sum / len(x)
y_mean = y_sum / len(y)

delta_x = [x_i - x_mean for x_i in x]
delta_y = [y_i - y_mean for y_i in y]

deltas_product_sum = sum(delta_x_i * delta_y_i for delta_x_i, delta_y_i in zip(delta_x, delta_y))
deltax_x_squaed = [delta_x_i ** 2 for delta_x_i in delta_x]
deltax_x_squaed_sum = sum(deltax_x_squaed)

slope_coefficient = deltas_product_sum / deltax_x_squaed_sum

print(slope_coefficient)

y_intercept = y_mean - (slope_coefficient * x_mean)

print(y_intercept)

# Plot points and linear regression line
plt.scatter(x, y, color='blue', s=50, label='Data points', zorder=3)
x_line = [min(x), max(x)]
y_line = [slope_coefficient * xi + y_intercept for xi in x_line]
plt.plot(x_line, y_line, color='red', linewidth=2, label='Linear regression')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()