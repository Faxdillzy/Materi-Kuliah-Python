def perpangkatan(basis, eksponen):
    hasil = basis ** eksponen
    return hasil 

# Penggunaan fungsi perpangkatan
basis = float(input("masukkan basis: "))
eksponen = float(input("masukkan eksponen: "))
hasil = perpangkatan(basis, eksponen)

print(f"{basis} pangkat {eksponen} = {hasil}")