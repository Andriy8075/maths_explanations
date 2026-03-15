def get_line_data(x, y):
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

    y_intercept = y_mean - (slope_coefficient * x_mean)

    return slope_coefficient, y_intercept