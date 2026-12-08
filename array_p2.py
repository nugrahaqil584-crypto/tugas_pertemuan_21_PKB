import pandas as pd
import numpy as np

print("")
df = pd.DataFrame({
    'Cabang': ['Jakarta', 'Jakarta', 'Jakarta', 'Surabaya', 'Surabaya', 'Bandung',' '],
    'Kategori': ['Elektronik', 'Elektronik', 'Fashion', 'Elektronik', 'Fashion', 'Fashion','Fashion'],
    'Penjualan': [1200, 800, 300, 1500, 400, 700,1000]
})

print("=== data awal ===")
print(df)

#cleansing
df = df.replace(r'^\s*$',np.nan, regex=True)

# 1. Named Aggregation: Menghasilkan nama kolom kustom dalam satu panggilan
print("")
ringkasan = df.groupby('Cabang').agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean'),
    transaksi_unik=('Kategori', 'nunique')
).reset_index()

print("=== ringkasan berdasarkan cabang ===")
print(ringkasan)

# 2. group berdasarkan cabang + kategori
grouped = df.groupby(['Cabang', 'Kategori']).agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean')
).reset_index()

print("\n=== ringkasan berdasarkan cabang dan kategori ===")
print(grouped)
print("")