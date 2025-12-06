import numpy as np

# membuat array
arr1 = np.array([1,2,3,4,5])
arr2 = np.array([[1,2,3],[4,5,6]])

print("Array 1D: ", arr1)
print("Array 2D:\n", arr2)

#operasi matematika
print("Penjumlahan: ", arr1 + 5)
print("Perkalian: ", arr1 * 2)

print("Mean : ", np.mean(arr1))
print("Standar Devias : ", np.std(arr1))

# membuat array dengan fungsi
zero = np.zeros(5)
ones = np.ones((2,3))
random_arr = np.random.rand(5)

print("Array Nol: ", zero)
print("Array Satu:\n", ones)
print("Array Acak: ", random_arr)