def tebak_dadu(jumlah_dadu):
    tebak = input("Apakah dadu hasilnya ganjil/genap = ").lower()

    t1 = 0
    t2 = 0
    t3 = 0

    if jumlah_dadu == 1:
        print("Masukkan tebakan angka dadu (1 sampai 6)")

        while True:
            try:
                t1 = int(input("Angka dadu 1 = "))
                if 1 <= t1 <= 6:
                    break
                else:
                    print("Angka harus antara 1 sampai 6")
            except:
                print("Input harus berupa angka")

    elif jumlah_dadu == 2:
        print("Masukkan tebakan 2 angka dadu")

        while True:
            try:
                t1 = int(input("Angka dadu 1 = "))
                if 1 <= t1 <= 6:
                    break
                else:
                    print("Angka harus antara 1 sampai 6")
            except:
                print("Input harus berupa angka")

        while True:
            try:
                t2 = int(input("Angka dadu 2 = "))
                if 1 <= t2 <= 6:
                    break
                else:
                    print("Angka harus antara 1 sampai 6")
            except:
                print("Input harus berupa angka")

    elif jumlah_dadu == 3:
        print("Masukkan tebakan 3 angka dadu")

        while True:
            try:
                t1 = int(input("Angka dadu 1 = "))
                if 1 <= t1 <= 6:
                    break
                else:
                    print("Angka harus antara 1 sampai 6")
            except:
                print("Input harus berupa angka")

        while True:
            try:
                t2 = int(input("Angka dadu 2 = "))
                if 1 <= t2 <= 6:
                    break
                else:
                    print("Angka harus antara 1 sampai 6")
            except:
                print("Input harus berupa angka")

        while True:
            try:
                t3 = int(input("Angka dadu 3 = "))
                if 1 <= t3 <= 6:
                    break
                else:
                    print("Angka harus antara 1 sampai 6")
            except:
                print("Input harus berupa angka")

    return tebak, t1, t2, t3