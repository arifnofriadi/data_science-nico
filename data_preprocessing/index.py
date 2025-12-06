import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler, RobustScaler
import matplotlib.pyplot as plt
import numpy as np

data = pd.DataFrame({
    'Umur': [25, 30, 35, 40, 45],
    'Pendapatan': [3000, 4000, 5000, 6000, 7000],
    'Pengalaman': [1, 3, 5, 7, 9]
})

print(data)

# inisiasi scaling
minmax = MinMaxScaler()
standard = StandardScaler()

# fit transform data
normalisasi = pd.DataFrame(minmax.fit_transform(data), columns=data.columns)
standarisasi = pd.DataFrame(standard.fit_transform(data), columns=data.columns)

# bandingkan hasil
print("\nData Normalisasi:\n", normalisasi)
print("\nData Standarisasi:\n", standarisasi)

# outlier
Q1, Q3 = np.percentile(data['Pendapatan'], [25, 75])
IQR = Q3 - Q1
lower, upper  = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR

outliers = data[(data['Pendapatan'] < lower) | (data['Pendapatan'] > upper)]
print("\nOutliers pada Pendapatan: \n", outliers)

cleaned = data.copy()
cleaned.loc[cleaned['Pendapatan'] > upper, 'Pendapatan'] = upper
print(cleaned)

robust = RobustScaler()
scaled_data = pd.DataFrame(robust.fit_transform(cleaned), columns=data.columns)
print("\nScaled Data: \n", scaled_data)

# scaling sesudah dan sebelum
fig, axes = plt.subplots(1, 5, figsize=(20, 6))

# data asli
axes[0].boxplot(data.values)
axes[0].set_title('Data Asli')
axes[0].set_xticklabels(data.columns)

# data normalisasi
axes[1].boxplot(normalisasi.values)
axes[1].set_title("Data Normalisasi")
axes[1].set_xticklabels(normalisasi.columns)

# data standarisasi
axes[2].boxplot(standarisasi.values)
axes[2].set_title("Data Standarisasi")
axes[2].set_xticklabels(standarisasi.columns)  

# pendpatan sebelum penangan outliers
axes[3].boxplot(data['Pendapatan'])
axes[3].set_title("Pendapatan Sebelum Outliers")

# pendpatan sesudah penangan outliers
axes[4].boxplot(scaled_data['Pendapatan'])
axes[4].set_title("Pendapatan Sesudah Outliers")

plt.show()