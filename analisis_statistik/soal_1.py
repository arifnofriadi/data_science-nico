# Diberikan data transaksi: [10, 20, 20, 30, 100], hitung mean, median, mode, variance (sample),dan standar deviasi (sample).

import numpy as np
from collections import Counter

data = np.array([10, 20, 20, 30, 100], dtype=float)

mean = data.mean()
median = np.median(data)
# mode
counts = Counter(data)
max_count = max(counts.values())
modes = [k for k, v in counts.items() if v == max_count]

sample_variance = data.var(ddof=1)
sample_std = data.std(ddof=1)

print("Mean: ", mean)
print("Median: ", median)
print("Mode: ", modes)
print("Variance: ", sample_variance)
print(f"Standar Deviasi: {sample_std:.2f}")