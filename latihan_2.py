import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("\nJAWABAN LATIHAN 2:")
print("-" * 20)

a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

# 2.1
print("2.1 a + b =", a + b)
print("2.1 a * b =", a * b)
print("2.1 a ** 2 =", a ** 2)

# 2.2
print("2.2 Mean a =", np.mean(a))
print("2.2 Median a =", np.median(a))
print("2.2 Std a =", np.std(a))

# 2.3
print("2.3 Max b =", np.max(b), "at index", np.argmax(b))
print("2.3 Min b =", np.min(b), "at index", np.argmin(b))

# 2.4
c = a[a > 2]
print("2.4 Elemen a > 2:", c)