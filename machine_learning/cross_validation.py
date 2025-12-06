from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

# muat dataset
data = load_iris()
x, y = data.data, data.target

# model
model = LogisticRegression(max_iter=200)

# cross validation dengan 5 fold/bagian
scores = cross_val_score(model, x, y, cv=5)

print("Cross validation scores:", scores)
print("Rata-rata akurasi:", scores.mean())