# install library yang dibutuhkan
# pandas, numpy, matplotlib
import pandas as pd

# membuat data dummy sederhana
data_mahasiswa = {
    'nama': ['Ali', 'Budi', 'Eko', 'Dewi', 'Sari'],
    'umur': [21, 20, 22, 23, 19],
    'nilai': [85, 90, 78, 88, 92]
}

# df merupakan singkatan dari DataFrame
df = pd.DataFrame(data_mahasiswa)
print("Data Mahasiswa:")
print(df)
print(f"\nRata-rata nilai: {df['nilai'].mean()}")