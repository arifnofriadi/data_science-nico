import pandas as pd
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from sklearn.feature_selection import SelectKBest, chi2

# load dataset iris
data = load_iris()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = data.target

# membuat fitur baru 
df['petal_ratio'] = df['petal length (cm)'] / df['petal width (cm)']

# seleksi fitur menggunakan metode statistik (chi-square)
x = df.drop('target', axis=1)
y = df['target']

# memilih 3 fitur terbaik
selector = SelectKBest(score_func=chi2, k=3)
x_new = selector.fit_transform(x, y)

# tampilkan fitur
selected_features = x.columns[selector.get_support()]
print("Fitur Terbaik:", selected_features.to_list())

# reduksi dimensi dengan PCA
pca = PCA(n_components=2)
x_pca = pca.fit_transform(x)

print("Bentuk data setelah PCA:", x_pca.shape)

# visualisasi dengan t-SNE
tsne = TSNE(n_components=2, random_state=42)
x_tsne = tsne.fit_transform(x)

print("Bentuk data setelah t-SNE:", x_tsne.shape)