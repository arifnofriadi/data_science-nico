from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# muat dataset
data = load_iris()
x, y = data.data, data.target

# split data train-test
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# model
model = LogisticRegression(max_iter=200)

# train model
model.fit(x_train, y_train)

# prediksi data test
y_pred = model.predict(x_test)

# confusion matrix
cm = confusion_matrix(y_test, y_pred)

sns.heatmap(cm, annot=True, cmap='Blues', fmt='d')
plt.xlabel('Prediksi')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

print(classification_report(y_test, y_pred))