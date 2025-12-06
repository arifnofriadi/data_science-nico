# Berikan contoh kode untuk mendeteksi outlier menggunakan z-score dan bandingkan hasilnya dengan metode IQR.

import numpy as np
import pandas as pd

# membuat data simulasi penjualan selama 365
np.random.seed(0)
days = pd.date_range('2024-01-01', periods=365)
sales = np.random.normal(loc=100, scale=20, size=365)

# tambahkan outlier
outlier_indicates = [10, 50, 200, 300]
sales[outlier_indicates[0]] = 5
sales[outlier_indicates[1]] = 300
sales[outlier_indicates[2]] = 400
sales[outlier_indicates[3]] = 0

# data frame
df = pd.DataFrame({
    'date': days,
    'sales': sales
})

df['day'] = df['date'].dt.day_of_year

# deteksi outlier dengan z-score
mean_sales = df['sales'].mean()
std_sales = df['sales'].std(ddof=0)

df['zscore'] = (df['sales'] - mean_sales) / std_sales # z = (x - u) / o

z_outliers = df[np.abs(df['zscore']) > 3]

# deteksi outlier dengan iqr
q1 = df['sales'].quantile(0.25)
q3 = df['sales'].quantile(0.75)
iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 - 1.5 * iqr

df['iqr_outlier'] = (df['sales'] < lower_bound) | (df['sales'] > upper_bound)
iqr_outliers = df[df['iqr_outlier']]

print("Deteksi Outlier dengan Z-Score:")
print(f"Rata-rata penjualan: {mean_sales:.2f}")
print(f"Standar Deviasi penjualan: {std_sales:.2f}")
print(f"Outlier Z-Score: {len(z_outliers)}")
print(z_outliers[['date', 'sales', 'zscore']])

print("\nDeteksi Outlier dengan IQR:")
print(f"Q1: {q1:.2f}, Q3: {q3:.2f}, IQR: {iqr:.2f}")
print(f"Batas bawah: {lower_bound:.2f}, Batas atas: {upper_bound:.2f}")
print(f"Outlier IQR: {len(iqr_outliers)}")
print(iqr_outliers[['date', 'sales']])

# bandingkan hasil antara z-scroe dan iqr
z_days = set(z_outliers['day'])
iqr_days = set(iqr_outliers['day'])

print("\nBandingkan hasil deteksi outlier:")
print("\nHari terdeteksi outlier oleh Z-Score: ", sorted(list(z_days)))
print("\nHari terdeteksi outlier oleh IQR: ", sorted(list(iqr_days)))
print("\nHari yang sama-sama terdeteksi oleh keduanya: ", sorted(list(z_days & iqr_days)))