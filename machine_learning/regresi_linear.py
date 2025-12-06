# memprediksi harga rumah berdasarkan luas tanah
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

x = np.array([
    [30, 2], 
    [50, 3], 
    [70, 3], 
    [90, 3], 
    [110, 4], 
    [130, 5], 
    [150, 6]
]) #luas rumah
y = np.array([300, 500, 700, 850, 1100, 1300, 1500]) #harga rumah

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

#  membuat model
model = LinearRegression()
model.fit(x_train, y_train)

#  lakukan prediksi
predictions = model.predict(x_test)

# hitung akurasi
mse= mean_squared_error(y_test, predictions)
print("Mean Square Error: ", mse)

#  regresi koefisien
print("Koefisien Model: ", model.coef_)
print("Intercept: ", model.intercept_)

# visualisasi
plt.scatter(x[:, 0], y, color='blue', label='Data Asli')
plt.plot(x_test[:, 0], predictions, color='red', label='Prediksi')
plt.title("Regresi Linear - Luas Rumah vs Harga Rumah")
plt.xlabel('Luas Rumah (m2)')
plt.ylabel('Harga Rumah (juta)')
plt.legend()
plt.show()