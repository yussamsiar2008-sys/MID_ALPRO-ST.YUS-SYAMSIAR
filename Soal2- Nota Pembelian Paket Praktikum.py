#Nama: St. Yus Syamsiar
#Nim: 22615047

# Data produk 
produk = ("Paket Kabel", 37500.50)
jumlah = 4

# Menghitung subtotal
subtotal = produk[1] * jumlah

# Menghitung diskon menggunakan if-else
if subtotal >= 150000:
    diskon = subtotal * 0.10
else:
    diskon = 0

# Menghitung total pembayaran
bayar = subtotal - diskon

# Menampilkan nota pembelian
print("\n===== NOTA PEMBELIAN PAKET PRAKTIKUM =====")
print(f"{'Nama Paket':<18}: {produk[0]}")
print(f"{'Jumlah':<18}: {jumlah:>10}")
print(f"{'Harga':<18}: Rp{produk[1]:>12,.2f}")
print(f"{'Subtotal':<18}: Rp{subtotal:>12,.2f}")
print(f"{'Diskon':<18}: Rp{diskon:>12,.2f}")
print(f"{'Total Bayar':<18}: Rp{bayar:>12,.2f}")
