#Nama: St. Yus Syamsiar
#Nim: 22615047

antrean = ["Fani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

# Menambahkan mahasiswa baru ke akhir antrean
antrean.append(nama_baru)

# Menambahkan mahasiswa prioritas ke awal antrean
antrean.insert(0, nama_prioritas)

# Melayani dan menghapus mahasiswa pertama
dilayani = antrean.pop(0)

# Menampilkan hasil antrean
print("\n===== ANTREAN KONSULTASI MAHASISWA =====")
print(f"{'Nama Dilayani':<18}: {dilayani}")
print(f"{'Sisa Antrean':<18}: {antrean}")
print(f"{'Jumlah Tersisa':<18}: {len(antrean)}")
print(f"{'Dua Terdepan':<18}: {antrean[:2]}")
