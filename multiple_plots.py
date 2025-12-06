import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

print("\nLATIHAN 8: Multiple Plots")
print("-" * 30)
"""
8.1 Buat subplot 2x2 yang berisi:
    - Plot 1: Line plot y = x^2 untuk x dari 0 sampai 10
    - Plot 2: Scatter plot data random
    - Plot 3: Bar plot dari DataFrame produk (harga vs produk)
    - Plot 4: Pie chart untuk kategori produk
"""
data = {
    'Produk': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker'],
    'Harga': [8000000, 150000, 500000, 2000000, 300000],
    'Stok': [10, 50, 25, 8, 15],
    'Kategori': ['Elektronik', 'Aksesoris', 'Aksesoris', 'Elektronik', 'Elektronik']
}

# 4.1
df = pd.DataFrame(data)

# Tulis jawaban di sini:
# 8.1
# membuat 100 titik antara 0 sampai 10
x_quad = np.linspace(0, 10, 100)
# menghitung nilai y = x2
y_quad = x_quad ** 2

plt.subplot(3, 2, 4) # posisi subplot baris ke-3, kolom ke-2, plot ke-4
plt.plot(x_quad, y_quad, 'r-', linewidth=2) # garis dengan ketebalan 2 dan warna merah
plt.title('y = x2')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)

# Scatter plot data random
plt.subplot(3, 2, 5)
# membuat 50 angka acak dengan distribusi normal (mean=0, std=1)
x_scatter = np.random.randn(50)
y_scatter = np.random.randn(50)

# membuat scatter plot
plt.scatter(x_scatter, y_scatter, alpha=0.6, c='purple')
plt.title('Scatter Plot Data Random')
plt.xlabel('x')
plt.ylabel('y')

# membuat bar plot dari DataFrame
plt.subplot(3, 2, 6)
plt.bar(df['Produk'], df['Harga'], color=['cyan', 'purple', 'green', 'blue', 'orange']) 
plt.title('Harga Produk')
plt.xlabel('Produk')
plt.ylabel('Harga')
plt.xticks(rotation=45)
plt.tight_layout()

# membuat pie chart kategori produk
plt.figure(figsize=(8, 6))
kategori_count = df['Kategori'].value_counts()
plt.pie(kategori_count.values, labels=kategori_count.index, autopct='%1.1f%%', startangle=90)
plt.title('Distribusi kategori produk')
plt.axis('equal')

plt.show()