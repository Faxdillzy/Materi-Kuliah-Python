def number_processor():
    try:
        numbers = input("Masukkan angka: ")
        num_list = [float(n) for n in numbers.split()]
        print("Jumlah total:", sum(num_list))
        print("Rata-rata:", sum(num_list) / len(num_list))
    except ValueError:
        print("Input tidak valid!")
    except ZeroDivisionError:
        print("Tidak ada angka yang dimasukkan!")

# Jalakan fungsi
number_processor()