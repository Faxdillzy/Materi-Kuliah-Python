# Meminta input dari user
kalimat = input("Masukkan kalimat: ")

# Menampilkan sebuah panjang kalimat
panjang = len(kalimat)
print(f"Panjang kalimat: {panjang} karakter")

# Kalimat huruf kapital
kapital = kalimat.upper()
print(f"Kalimat huruf kapital: {kapital}")

# Hitung sebuah jumlah huruf 'a' (case insensitive)
jumlah_a = kalimat.lower().count('a')
print(f"Jumlah hruf 'a': {jumlah_a}")

# Perikasa apakah sebuah kalimat mengandung sebuah kata 'python'
kata_python = kalimat.lower().endswith('python')
print(f"Apakah kalimat mengandung kata 'python'? (diakhiri_python)")

# Lima karakter terakhir
lima_karakter = kalimat[:5]
print(f"5 karakter terakhir: {lima_karakter}")

# Cari indekas kata 'saya' (case insensitive)
kata_cari = "saya"
indeks = kalimat.lower().find(kata_cari)
print(f"Indeks kata 'saya': {indeks}")