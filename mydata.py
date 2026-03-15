import matplotlib.pyplot as plt
import get_line_data
# Low-correlation scattered data: y-on-x and x-on-y regressions diverge strongly
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = [9, 2, 8, 3, 7, 4, 6, 5, 9, 2]

slope_coefficient, y_intercept = get_line_data.get_line_data(x, y)
slope_coefficient_reversed, y_intercept_reversed = get_line_data.get_line_data(y, x)

print(slope_coefficient, y_intercept)
print(slope_coefficient_reversed, y_intercept_reversed)

plt.scatter(x, y, color='blue', s=50, label='Data points', zorder=3)

# Plotting the "straight" regression line (y vs x)
x_line = [min(x), max(x)]
y_line = [slope_coefficient * xi + y_intercept for xi in x_line]
plt.plot(x_line, y_line, color='red', linewidth=2, label='y vs x regression')

# Plotting the "reversed" regression line (x vs y, plotted as x=f(y))
y_line_rev = [min(y), max(y)]
# For each y, compute predicted x according to x = slope * y + intercept (from reversed coefficients)
x_line_rev = [slope_coefficient_reversed * yi + y_intercept_reversed for yi in y_line_rev]
plt.plot(x_line_rev, y_line_rev, color='green', linewidth=2, linestyle='--', label='x vs y regression')

plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()