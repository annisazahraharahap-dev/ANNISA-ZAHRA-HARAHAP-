# fungsi
Nama = (input("Masukkan Nama :"))
def linear_search(daftar_data, target):
    panjang_data = len(daftar_data)

    for index in range(panjang_data):
        if daftar_data[index] == target:
            return index
    return print("data tidak ada")

antrian = ["Mutiara", "Nicun", "Reva", "Mei", "Axel", "Dylan"]
posisi = linear_search(antrian, Nama)
print("Posisi index Ke - ", posisi)
