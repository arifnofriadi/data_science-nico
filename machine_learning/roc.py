from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import label_binarize
from sklearn.metrics import roc_curve, auc
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt

# muat dataset
data = load_iris()
x, y = data.data, data.target

y_bin = (y == 0).astype(int) # binari label (setosa vs other)

# split data train-test
x_train, x_test, y_train, y_test = train_test_split(x, y_bin, test_size=0.3, random_state=42)

# train logistic regression model
model_bin = LogisticRegression(max_iter=200)
model_bin.fit(x_train, y_train)

# prediksi probabilitas
y_prob = model_bin.predict_proba(x_test)[:, 1]

# hitung roc
fpr, tpr, _ = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)

print("ROC AUC:", roc_auc)

plt.plot(fpr, tpr, label=f'ROC AUC = {roc_auc:.2f}')
plt.plot([0, 1], [0, 1], 'k--')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('ROC Curve')
plt.legend()
plt.show()

