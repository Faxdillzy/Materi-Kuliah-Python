def cari_angka_special():
    '''
    Fungsi ini mencari sebuah angka - angka dalam deret yang dapat dibagi dan dikali dengan angka tertentu.
    Penggunaannya dapat memasukkan deret angka, angka pembagi, dan angka perkalian.
    '''

    # meminta pengguna untuk memasukkan deret angka
    input_deret = input("Masukkan deret angka (pisahkan dengan spasi): ")
    deret_angka = [int(angka) for angka in input_deret.split()]

    # meminta pengguna untuk memasukkan angka pembagian
    pembagi = int(input("Masukkan angka pembagi: "))

    # meminta pengguna memasukkan angka perkalian
    perkalian = int(input("Masukkan angka perkalian: "))

    # inisaliasai list untuk menyimpan hasilnya
    angka_yang_bisa_dibagi = []
    angka_yang_bisa_dikalikan = []
    hasil_pembagian = []
    hasil_perkalian = []

    # mengecek melalui deret angka
    for angka in deret_angka:
        # memeriksa apakah angka itu dapat dibagi
        if angka % pembagi == 0:
            angka_yang_bisa_dibagi.append(angka)
            hasil_pembagian.append(angka / pembagi)

        # memeriksa apakah angka dapat dikali
        if angka % perkalian == 0:
            angka_yang_bisa_dikalikan.append(angka)
            hasil_perkalian.append(angka * perkalian)

        # menampilkan sebuah hasil
        print("\nDeret angka:", deret_angka)
        print("Angka yang dapat dibagi {}: {}".format(pembagi, angka_yang_bisa_dibagi))
        print("Hasil pembagian:", hasil_pembagian)
        print("Angka yang dapat dikali {}: {}".format(perkalian, angka_yang_bisa_dikalikan))
        print("Hasil perkalian:", hasil_perkalian)

# memanggil fungsi
cari_angka_special()