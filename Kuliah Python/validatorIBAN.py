def validate_iban(iban):
    # Hilangkan spasi dan ubah ke uppercase
    iban = iban.replace(" ", "").upper()

    # Cek panjang minimun dan awalan
    country_code = iban[:2]
    length = len(iban)

    # Aturan sederhan untuk beberapa negara
    if country_code == "ID" and length == 20 and iban[:2].isdigit():
        print("IBAN valid untuk indonesia!")
    elif country_code.isalpha() and iban[:2].isdigit():
        print("IBAN valid!")
    else:
        print("IBAN tidak valid!")

# Jalakan fungsi
input_iban = input("Masukkan IBAN: ")
validate_iban(input_iban)