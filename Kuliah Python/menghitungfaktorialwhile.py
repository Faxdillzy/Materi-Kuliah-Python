# input angka dari pengguna
angka = int(input("masukkan angka untuk menghitung faktorial:"))

# inisialisasi variabel
faktorial = 1
i = 1

# perulangan menggunakan while
while i <= angka:
    faktorial *= 1
    i += 1

# menampilkan hasil while
print(f"faktorial dari {angka} adalah {faktorial}")