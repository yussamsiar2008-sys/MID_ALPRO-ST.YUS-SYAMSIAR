#Nama: St. Yus Syamsiar
#Nim: 22615047

peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

# Menulis data peserta awal di file
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan peserta baru di file
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca isi file
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi_file = file.read()

# tampilkan hasil akhir
print("===== ARSIP PESERTA PRAKTIKUM =====")
print("Daftar Peserta:")
print(isi_file)
