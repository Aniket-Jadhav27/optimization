import math

# Golden Ratio Search
# Objective function: f(x) = x^3 - 3x^2 + 7
# Search interval: [1, 3]

def f(x):
    return x**3 - 3*x**2 + 7


def golden_ratio_search(f, a, b, tol=1e-6, max_iter=100):
    # Golden ratio conjugate
    r = (math.sqrt(5) - 1) / 2

    # Initial interior points
    x1 = b - r * (b - a)
    x2 = a + r * (b - a)

    f1 = f(x1)
    f2 = f(x2)

    iteration = 0

    while abs(b - a) > tol and iteration < max_iter:
        iteration += 1

        if f1 > f2:
            # Minimum lies in [x1, b]
            a = x1
            x1 = x2
            f1 = f2

            x2 = a + r * (b - a)
            f2 = f(x2)

        else:
            # Minimum lies in [a, x2]
            b = x2
            x2 = x1
            f2 = f1

            x1 = b - r * (b - a)
            f1 = f(x1)

    x_min = (a + b) / 2
    f_min = f(x_min)

    return x_min, f_min, iteration


# Given interval
a = 1.0
b = 3.0

# Perform Golden Ratio Search
x_min, f_min, iterations = golden_ratio_search(f, a, b)

# Display result
print("Golden Ratio Search")
print("-------------------")
print("Objective function: f(x) = x^3 - 3x^2 + 7")
print(f"Initial interval: [{a}, {b}]")
print(f"Approximate minimum x = {x_min:.6f}")
print(f"Minimum value f(x) = {f_min:.6f}")
print(f"Number of iterations = {iterations}")
