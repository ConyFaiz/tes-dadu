import random

def acak_dadu():

    print("==================================")
    print("|          permainan dadu        |")
    print("==================================")

    jumlah_dadu = 0

    while jumlah_dadu < 1 or jumlah_dadu > 3:
        try:
            jumlah_dadu = int(input("pilih berapa dadu yang ingin kamu lempar (1-3): "))
        except:
            print("anda memasukkan huruf, silahkan masukkan angka")

    print("jumlah dadu yang ingin anda lempar adalah =", jumlah_dadu)

    dadu1 = 0
    dadu2 = 0
    dadu3 = 0

    if jumlah_dadu == 1:
        print("==================================")
        print("       anda memilih 1 dadu")
        print("==================================")

        dadu1 = random.randint(1, 6)

    elif jumlah_dadu == 2:
        print("==================================")
        print("       anda memilih 2 dadu")
        print("==================================")

        dadu1 = random.randint(1, 6)
        dadu2 = random.randint(1, 6)

    elif jumlah_dadu == 3:
        print("==================================")
        print("       anda memilih 3 dadu")
        print("==================================")

        dadu1 = random.randint(1, 6)
        dadu2 = random.randint(1, 6)
        dadu3 = random.randint(1, 6)

    total = dadu1 + dadu2 + dadu3

    if total % 2 == 0:
        jenis = "genap"
    else:
        jenis = "ganjil"

    return jumlah_dadu, dadu1, dadu2, dadu3, total, jenis
