# pandas digunakan untuk manipulasi data
# matplotlib digunakan untuk visualisasi data
# seaborn digunakan untuk visualisasi data
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# load dan eksplorasi data
df = pd.read_csv('data_cafe.csv', parse_dates=['date'])
print("\nSample Data")
print(df.head())

# feature engineering
df['revenue_test'] = df['price'] * df['quantity']
print("\nData dengan kolom revenue test")
print(df.head())

# analisis agregat
revenue_by_product = df.groupby('product')['revenue_test'].sum().sort_values(ascending=False)
revenue_by_region = df.groupby('region')['revenue'].sum()
revenue_by_date = df.groupby('date')['revenue'].sum()

# asccending (asc) = mengurutkan nilai terkecil ke terbesar
# descending (desc) = mengurutkan nilai terbesar ke terkecil
# nilai kebenaran True dan False
# True berarti benar
# False berarti salah

print("\nRevenue berdasarkan produk")
print(revenue_by_product)

# visualisasi
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Revenue per produk
revenue_by_product.plot(kind='bar', ax=axes[0, 0], title='Revenue per Produk')
axes[0, 0].set_ylabel('Revenue')

# Revenue per region
revenue_by_region.plot(kind='pie', ax=axes[0,1], title='Revenue by Region', autopct='%1.1f%%')

# revenue per taggal
revenue_by_date.plot(kind='line', ax=axes[1,0], title='Revenue Trend Over Time')
axes[1,0].set_ylabel('Revenue')

# Heatmap penjualan per produk per region
pivot_table = df.pivot_table(values='revenue', index='category', columns='region', aggfunc='sum', fill_value=0)
sns.heatmap(pivot_table, annot=True, fmt=".1f", ax=axes[1,1], cmap='YlGnBu')
axes[1,1].set_title('Heatmap Penjualan per Produk per Region')

plt.tight_layout()
plt.show()