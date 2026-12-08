# Nama: St. Yus Syamsiar
# NIM: 22615047

# masukkan data peserta
nama = input("Masukkan nama  : ")
nim = input("Masukkan NIM   : ")
kelas = input("Masukkan kelas : ")

# Membersihkan dan mengubah format data
nama = nama.strip().title()
kelas = kelas.strip().upper()

# Membuat kode peserta
kode = kelas + "-" + nim[-3:]

# Menampilkan kartu peserta
print("\n===== KARTU PESERTA PRAKTIKUM =====")
print(f"{'Nama':<12}: {nama}")
print(f"{'NIM':<12}: {nim}")
print(f"{'Kelas':<12}: {kelas}")
print(f"{'Kode Peserta':<12}: {kode}")