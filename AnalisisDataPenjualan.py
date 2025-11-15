import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Data_Penjualan_Toko_Online.csv")
print(df.head())

print(df.info())
print(df.isnull().sum())
# Jika ada nilai kosong
df = df.dropna()

print("Statistik Deskriptif:")
print(df.describe())

print("\nProduk Terlaris:")
print(df.groupby("Produk")["Jumlah"].sum().sort_values(ascending=False))

df["Diskon"] = 0.10   # diskon 10%

df["Pendapatan Bersih"] = df["Pendapatan"] - (df["Pendapatan"] * df["Diskon"])

plt.figure(figsize=(8,5))
sns.barplot(data=df, x="Produk", y="Pendapatan Bersih", estimator=sum, errorbar=None)
plt.title("Total Pendapatan Bersih per Produk")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

df.to_csv("analisis_diskon.csv", index=False)
print("File analisis dengan diskon telah disimpan sebagai analisis_diskon.csv")

plt.figure(figsize=(8,5))
sns.barplot(data=df, x="Produk", y="Pendapatan", estimator=sum, errorbar=None)
plt.title("Total Pendapatan per Produk")
plt.show()

plt.figure(figsize=(10,5))
sns.lineplot(data=df, x="Tanggal", y="Pendapatan", marker="o")
plt.title("Tren Pendapatan Mingguan")
plt.show()

df.to_csv("hasil_analisis_penjualan.csv", index=False)
print("Data hasil analisis telah disimpan sebagai hasil_analisis_penjualan.csv")
