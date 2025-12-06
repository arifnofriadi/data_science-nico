from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression

data = load_iris()
x = data.data #fitur
y = data.target #target

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
model = LogisticRegression()
model.fit(x_train, y_train)
predictions = model.predict(x_test)

accuracy = accuracy_score(y_test, predictions)

print("Akurasi Model:", accuracy)

sample = [[5.1, 3.5, 1.4, 0.2]] #input baru
predicted_class = model.predict(sample)
print("Prediksi untuk sampel baru:", data.target_names[predicted_class][0])