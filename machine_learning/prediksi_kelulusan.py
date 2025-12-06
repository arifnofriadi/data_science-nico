import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# dataset
data = {
    'jamBelajar': [5, 10, 15, 20, 2, 8, 12, 15, 18, 7],
    'Kehadiran': [60, 80, 90, 95, 40, 74, 85, 98, 88, 70],
    'NilaiTugas': [65, 75, 85, 95, 50, 72, 88, 97, 90, 78],
    'Lulus': [0, 1, 1, 1, 0, 1, 1, 1, 1, 0] # 0 = tidak lulus, 1 = lulus
}

df = pd.DataFrame(data)

x = df[['jamBelajar', 'Kehadiran', 'NilaiTugas']] # fitur
y = df['Lulus'] # target

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)

# model klasifikasi
model = LogisticRegression()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)

print("Akurasi Model", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))