import pandas as pd
import os

pd.set_option('display.max_columns', 50)

filename = 'data.csv'

print("Direktori kerja: ", os.getcwd())
if (os.path.exists(filename)):
    print("File ditemukan")
    try:
        print("Membaca file...")
        table = pd.read_csv(filename)
        print(table.head())
        print(table)

        # membaca data car hanya brand Audi
        print("\nMobil dengan merek Audi:\n")
        print(table[table['Brand'] == 'Audi'])
    except Exception as e:
        print(f"Error membaca file: {e}")
else:
    print(f"File tidak ditemukan. File di folder: {os.listdir(',')}")
    abs_path = input("Masukkan path lengkap file CSV: ")
    if os.path.exists(abs_path):
        print("File ditemukan")
        table = pd.read_csv(abs_path)
        print(table.head())
    else:
        print("File tidak ditemukan")

