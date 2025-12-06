import pandas as pd

print("LATIHAN 4: Membuat DataFrame")
print("-" * 30)
"""
4.1 Buat DataFrame dari dictionary berikut:
    data = {
        'Produk': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker'],
        'Harga': [8000000, 150000, 500000, 2000000, 300000],
        'Stok': [10, 50, 25, 8, 15],
        'Kategori': ['Elektronik', 'Aksesoris', 'Aksesoris', 'Elektronik', 'Elektronik']
    }

4.2 Tampilkan 3 baris pertama
4.3 Tampilkan informasi umum DataFrame (info, describe)
4.4 Tampilkan nama kolom dan jumlah baris
"""

# Tulis jawaban di sini:
data = {
    'Produk': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker'],
    'Harga': [8000000, 150000, 500000, 2000000, 300000],
    'Stok': [10, 50, 25, 8, 15],
    'Kategori': ['Elektronik', 'Aksesoris', 'Aksesoris', 'Elektronik', 'Elektronik']
}

# 4.1
df = pd.DataFrame(data)
print("Data Frame:\n", df)

# 4.2
print("\n3 Baris Pertama dari Data Frame:\n", df.head(3))
# 4.3
print("\n Infromasi Data Frame:", df.info())
print("\n Deskripsi Data Frame:", df.describe())
# 4.4
print("\nJumlah kolom:", df.columns.tolist())
print("\nJumlah baris:", len(df))