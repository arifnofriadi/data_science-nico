# inisiasi spark
from pyspark.sql import SparkSession
from pyspark.sql.functions import format_number, concat, lit

# membuat spark session
spark = SparkSession.builder.appName("Latihan Big Data").getOrCreate()
print("SparkSession berhasil dibuat")


# data penjualan
data_penjualan = [
    ("Laptop", "Elektronik", 15000000, 5),
    ("Mouse", "Elektronik", 250000, 150),
    ("Meja Kantor", "Furniture", 1500000, 20),
    ("Kursi Gaming", "Furniture", 3500000, 30),
    ("Keyboard", "Elektronik", 800000, 80),
    ("Lampu Meja", "Furniture", 300000, 50),
    ("Monitor", "Elektronik", 4000000, 40)
]

kolom = ["produk", "kategori", "harga", "jumlah"]

# membuat data frame
df = spark.createDataFrame(data_penjualan, kolom)

df.show()

# menampilkan skema data
df.printSchema()

# tambahkan kolom revenue
df = df.withColumn("revenue", df.harga * df.jumlah)

# format currency
df = df.withColumn("harga_formatted", concat(lit("Rp "), format_number("harga", 0)))
df = df.withColumn("revenue_formatted", concat(lit("Rp "), format_number("revenue", 0)))

df.select("produk", "kategori", "harga_formatted", "jumlah", "revenue_formatted").show()

# filter produk dengan harga > 1 juta
print("Filter produk dengan harga > 1 juta")
df_filtered = df.filter(df.harga > 1000000)
df_filtered.select("produk", "kategori", "harga_formatted", "jumlah").show()

# total pendapatan (revenue) untuk setiap kategori produk
print("Total pendapatan (revenue) untuk setiap kategori produk")
df_revenue = df.groupBy("kategori").sum("revenue").withColumn("sum(revenue)_formatted", concat(lit("Rp "), format_number("sum(revenue)", 0)))
df_revenue.select("kategori", "sum(revenue)_formatted").show()

# produk dengan jumlah terjual paling tinggi
print("Produk dengan jumlah terjual paling tinggi")
df_terlaris = df.orderBy(df.jumlah.desc()).limit(1)
df_terlaris.show()

# transaksi yang bernilai tinggi (revenue > 1 juta)
print("Transaksi yang bernilai tinggi (revenue > 1 juta)")
df_high_value = df.filter(df.revenue > 1000000)
df_high_value.select("produk", "kategori", "harga_formatted", "jumlah", "revenue_formatted").show()

# rata-rata harga produk di setiap kategori
print("Rata-rata harga produk di setiap kategori")
df_avg_price = df.groupBy("kategori").avg("harga").withColumn("avg(harga)_formatted", concat(lit("Rp "), format_number("avg(harga)", 0)))
df_avg_price.select("kategori", "avg(harga)_formatted").show()

# hitung total penjualan per kategori
print("Hitung total penjualan per kategori")
df_penjualan = df.groupBy("kategori").sum("jumlah")
df_penjualan.show()

spark.stop()