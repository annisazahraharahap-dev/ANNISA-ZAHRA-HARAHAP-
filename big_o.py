# Daftar mahasiswa
mahasiswa = ["Andi", "Budi", "Citra", "Dinda", "Eko"]

# Menghitung jumlah perbandingan
jumlah_perbandingan = 0

# Perulangan pertama
for mhs1 in mahasiswa:

    # Perulangan kedua
    for mhs2  in mahasiswa:
        jumlah_perbandingan += 1
        print(mhs1, "dibandingkan dengan", mhs2)

print("Total perbandingan:", jumlah_perbandingan)