def cetak_nam(*args):
    print("nama")

cetak_nam("fadillah", "cemong", "gendis")

def info(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")

info(nama = "fadillah", umur = 18, kota = "bekasi")
