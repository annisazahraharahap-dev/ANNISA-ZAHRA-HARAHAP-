
# Daftar buah
buah = ["Anggur", "Apel", "Jeruk", "Mangga", "Pisang", "Semangka"]

print("===== PROGRAM PENCARIAN BUAH =====")
print("Daftar buah:", buah)

print("1. Linear Search")
print("2. Binary Search")

pilihan = int(input("Pilih metode pencarian: "))
cari = input("Masukkan nama buah: ").strip().title()

jumlah_perbandingan = 0

if pilihan == 1:

    # LINEAR SEARCH
    print("--- LINEAR SEARCH ---")

    ditemukan = False

    for i in range(len(buah)):
        jumlah_perbandingan += 1

        print("Memeriksa:", buah[i])

        if buah[i] == cari:
            print("Buah ditemukan!")
            print("Indeks:", i)
            ditemukan = True
            break

    if ditemukan == False:
        print("Buah tidak ditemukan!")

    print("Jumlah perbandingan:", jumlah_perbandingan)

elif pilihan == 2:

    # BINARY SEARCH
    print("--- BINARY SEARCH ---")

    awal = 0
    akhir = len(buah) - 1
    ditemukan = False

    while awal <= akhir:
        tengah = (awal + akhir) // 2

        jumlah_perbandingan += 1

        print("Memeriksa:", buah[tengah])

        if buah[tengah] == cari:
            print("Buah ditemukan!")
            print("Indeks:", tengah)
            ditemukan = True
            break

        elif buah[tengah] < cari:
            awal = tengah + 1

        else:
            akhir = tengah - 1

    if ditemukan == False:
        print("Buah tidak ditemukan!")

    print("Jumlah perbandingan:", jumlah_perbandingan)

else:
    print("Pilihan tidak valid!")
