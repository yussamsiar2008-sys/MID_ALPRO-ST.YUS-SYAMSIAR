#Nama: St. Yus Syamsiar
#Nim: 22615047


# Data mahasiswa
data = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]

# Inisialisasi total nilai akhir
total_nilai = 0

# Menampilkan judul tabel
print("\n========== REKAP NILAI PRAKTIKUM ==========")
print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("-" * 47)

# Menghitung nilai akhir menggunakan satu loop
for nama, tugas, kuis in data:
    nilai_akhir = (tugas * 0.60) + (kuis * 0.40)
    total_nilai += nilai_akhir

    print(f"{nama:<12}{tugas:>10.2f}{kuis:>10.2f}{nilai_akhir:>15.2f}")

# Menghitung rata-rata nilai akhir kelas
rata_rata = total_nilai / len(data)

# tampilkan rata-rata
print("-" * 47)
print(f"{'Rata-rata Kelas':<32}{rata_rata:>15.2f}")
