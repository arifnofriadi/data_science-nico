import pandas as pd
from sklearn.preprocessing import StandardScaler

#  === DATA CLEANING ===
# data awal
data = {
    'Kategori': ['Elektronik', 'Elektronik', 'Pakaian', 'Pakaian', 'Makanan', 'Makanan', None],
    'Produk': ['Laptop', 'Mouse', 'Kemeja', 'Celana', 'Mie Goreng', 'Kopi', 'Roti'],
    'Harga_Satuan': [8000000, 150000, 500000, 200000, 30000, None, 5000],
    'Jumlah_Terjual': [10, 25, 40, None, 100, 80, 60]
}

df = pd.DataFrame(data)
print("=== Data Awal ===")
print(df)

# mengisi nilai kosong dengan nilai rata-rata
df['Jumlah_Terjual'].fillna(df['Jumlah_Terjual'].mean(), inplace=True)

# mengisi nilai kosong dengan nilai median
df['Harga_Satuan'].fillna(df['Harga_Satuan'].median(), inplace=True)

# menghapus baris dengan kategori yang kosong
df.dropna(subset=['Kategori'], inplace=True)

print("\n=== Data Setelah Pembersihan ===")
print(df)

# === DATA TRANSFORMATION ===
# membuat kolom baru `total_penjualan`
df['Total_Penjualan'] = df['Harga_Satuan'] * df['Jumlah_Terjual']

print("\n=== Data Setelah Menambah Kolom Total Penjualan ===")
print(df)

# normalisasi kolom harga agar skala seragam
scaler = StandardScaler()
df[['Harga_Satuan']] = scaler.fit_transform(df[['Harga_Satuan']])

print("\n=== Data Setelah Normalisasi Harga ===")
print(df)

# === GROUPING === 
grouped = df.groupby('Kategori').agg({
    'Total_Penjualan': 'sum',
    'Jumlah_Terjual': 'mean'
}).reset_index()

def format_rupiah(x):
    return f"Rp{x:,.0f}".replace(",", ".")

grouped['Total_Penjualan'] = grouped['Total_Penjualan'].apply(format_rupiah)
grouped['Jumlah_Terjual'] = grouped['Jumlah_Terjual'].round(2)

print("\n=== Data Setelah Grouping Berdasarkan Kategori ===")
print(grouped)


