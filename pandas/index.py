# Series
import pandas as pd

print("SERIES~\n")
nilai = pd.Series([85, 92, 78], index=['Ali', 'Budi', 'Eko'], name='Nilai Siswa')
print(nilai)

# DataFrame

print("DATA FRAME~\n")
data = {
    'Matematika': [92, 90, 78],
    'Bahasa Inggris': [87, 65, 90]
}

df = pd.DataFrame(data, index=['Ali', 'Budi', 'Eko'])
# print(df)
print("\nNilai Matematika > 80:\n", df[df['Matematika'] > 80])

eng_max_to_min = df.sort_values('Bahasa Inggris', ascending=False)
print("\nNilai Bahasa Inggris dari yang terbesar ke terkecil:\n", eng_max_to_min)