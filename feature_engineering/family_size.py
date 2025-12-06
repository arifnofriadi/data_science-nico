import seaborn as sns
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.decomposition import PCA

# load data
df = sns.load_dataset('titanic')
print("Contoh data awal")
print(df.head())

# membuat fitur baru
df['FamilySize'] = df['sibsp'] + df['parch'] + 1
df['IsAlone'] = (df['FamilySize'] == 1).astype(int)

# encoding
df['Sex'] = df['sex'].map({
    'male': 0,
    'female': 1
})

# seleksi fitur
features = ['pclass', 'Sex', 'age', 'fare', 'FamilySize', 'IsAlone'] 
target = 'survived'

df = df.dropna(subset=[target])
x = df[features]
y = df[target]

# reduksi PCA
pca = PCA(n_components=3)
x_pca = pca.fit_transform(x.fillna(0))

# split data menjadi data training dan testing
x_train, x_test, y_train, y_test = train_test_split(x_pca, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=200)
model.fit(x_train, y_train)

# prediksi hasil pada data test
y_pred = model.predict(x_test)

# evaluasi
akurasi = accuracy_score(y_test, y_pred)
print("\nAkurasi model setelah Feature Egineering:", akurasi)

# info tambahan
print("\nKomponen Utama PCA")
print(pd.DataFrame(pca.components_, columns=features, index=['PC1', 'PC2', 'PC3']))