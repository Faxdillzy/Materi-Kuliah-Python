def caesar_cipher(text, shift):
    result = ''
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Mengeser dan mengwrap aroud menggunakan modulo
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            result += char 
    return result

# Jalankan fungsi
text = input("Masukkan teks: ")
shift = int(input("Masukkan jumlah penggeseran: "))

encrypted = caesar_cipher(text, shift)
print("Teks terenkripsi:", encrypted)