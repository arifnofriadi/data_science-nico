import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# membuat dataset penjualan harian
np.random.seed(42)

# misal ada 200 transaksi dengan 50 base sales, sd 15 tambahkan outlier
sales = np.random.normal(loc=50, scale=15, size=200)

# tambahkan outlier
outlier = np.array([300, 250, 400])
sales_with_outlier = np.concatenate([sales, outlier])

# dataframe
df = pd.DataFrame({'sales_k': sales_with_outlier})

# statistik deskriptif
desc = df['sales_k'].describe()
mean = df['sales_k'].mean()
median = df['sales_k'].median()
std = df['sales_k'].std(ddof=1)
mode = df['sales_k'].mode().iloc[0]
variance = df['sales_k'].var(ddof=1)

print("Statistik Deskriptif:", desc)
print("\n")
print(f"Mean: {mean:.2f}, Median: {median:.2f}, Mode: {mode:.2f}")
print(f"Standard Deviasi: {std:.2f}, Variance: {variance:.2f}")

# histogram dan boxplot
plt.figure(figsize=(10, 4))
plt.subplot(1,2,1)
plt.hist(df['sales_k'], bins=20, edgecolor='black')
plt.title("Histogram Penjualan")
plt.xlabel("Sales (k)")
plt.ylabel("Frekuensi")

plt.subplot(1,2,2)
plt.boxplot(df['sales_k'], vert=True)
plt.title("Boxplot Penjualan")
plt.ylabel("Sales (k)")

plt.tight_layout()
plt.show()