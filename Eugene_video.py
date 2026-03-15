from math import sqrt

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

delta_y_squared = [delta_y_i ** 2 for delta_y_i in delta_y]
delta_y_squared_sum = sum(delta_y_squared)

denominator = sqrt(deltax_x_squaed_sum * delta_y_squared_sum)

Pearson_correlation_coefficient = deltas_product_sum / denominator

print('Pearson_correlation_coefficient: ', Pearson_correlation_coefficient)

Sy = sqrt(delta_y_squared_sum / (len(y) - 1))

Sx = sqrt(deltax_x_squaed_sum / (len(x) - 1))

slope_coefficient = Pearson_correlation_coefficient * (Sy / Sx)

y_intercept = y_mean - (slope_coefficient * x_mean)

print('slope_coefficient: ', slope_coefficient)
print('y_intercept: ', y_intercept)