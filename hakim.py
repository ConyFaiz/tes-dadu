from fitri import acak_dadu
from cony import tebak_dadu

while True:

    jumlah_dadu, dadu1, dadu2, dadu3, total, jenis = acak_dadu()

    print("anda hanya memiliki 3 kesempatan untuk menebak angka dadu")

    kesempatan = 3
    
    while kesempatan > 0:

        print("==================================")
        print("kesempatan ke-", 4 - kesempatan)
        print("==================================")

        tebak, t1, t2, t3 = tebak_dadu(jumlah_dadu)

        if jumlah_dadu == 1:

            if tebak == jenis and t1 == dadu1:
                print("selamat anda benar nilai dadu adalah", jenis, "dan angka dadu adalah", total)
                break

            elif t1 == dadu1 and tebak != jenis:
                print("angka dadu benar, namun nilai dadu salah")

            elif tebak == jenis and t1 != dadu1:
                print("nilai dadu benar, namun angka dadu salah")

            else:
                print("tebakan anda salah, silahkan coba lagi")

        elif jumlah_dadu == 2:

            if tebak == jenis and t1 == dadu1 and t2 == dadu2 :
                print("selamat anda benar nilai dadu adalah", jenis, "dan total angka dadu adalah", total)
                break

            elif tebak != jenis and t1 == dadu1 and t2 != dadu2:
                print("tebakan angka dadu1 anda benar, namun nilai dadu dan dadu2 salah")
            
            elif tebak != jenis and t1 != dadu1 and t2 == dadu2 :
                print("tebakan angka dadu2 anda benar, namun nilai dadu dan dadu1 salah")
            
            elif tebak == jenis and t1 == dadu1 and t2 != dadu2 :
                print("tebakan nilai dadu dan angka dadu1 anda benar, namun dadu2 salah")
            
            elif tebak == jenis and t1 != dadu1 and  t2 == dadu2 :
                print("tebakan nilai dadu dan angka dadu2 anda benar, namun dadu1 salah")

            elif tebak != jenis and (t1 == dadu1 and t2 == dadu2) :
                print("tebakan angka dadu anda benar, namun nilai dadu salah")

            elif tebak == jenis and (t1 != dadu1 or t2 != dadu2 ):
                print("tebakan angka anda salah, namun nilai dadu benar")

            else:
                print("tebakan anda salah, silahkan coba lagi")

        elif jumlah_dadu == 3:

            if tebak == jenis and t1 == dadu1 and t2 == dadu2 and t3 == dadu3:
                print("selamat anda benar nilai dadu adalah", jenis, "dan total angka dadu adalah", total)
                break
            
            elif tebak != jenis and t1 == dadu1 and t2 != dadu2 and t3 != dadu3:
                print("tebakan angka dadu1 anda benar, namun nilai dadu, dadu2, dan dadu3 salah")

            elif tebak != jenis and t1 != dadu1 and t2 == dadu2 and t3 != dadu3:
                print("tebakan angka dadu2 anda benar, namun nilai dadu, dadu1, dan dadu3 salah")

            elif tebak != jenis and t1 != dadu1 and t2 != dadu2 and t3 == dadu3:
                print("tebakan angka dadu3 anda benar, namun nilai dadu, dadu1, dan dadu2 salah")

            elif tebak == jenis and t1 == dadu1 and t2 != dadu2 and t3 != dadu3:
                print("tebakan nilai dadu dan dadu1 anda benar, namun dadu2 dan dadu3 salah")

            elif tebak == jenis and t1 != dadu1 and t2 == dadu2 and t3 != dadu3:
                print("tebakan nilai dadu dan dadu2 anda benar, namun dadu1 dan dadu3 salah")

            elif tebak == jenis and t1 != dadu1 and t2 != dadu2 and t3 == dadu3:
                print("tebakan nilai dadu dan dadu3 anda benar, namun dadu1 dan dadu2 salah")

            elif tebak != jenis and t1 == dadu1 and t2 == dadu2 and t3 != dadu3:
                print("tebakan angka dadu1 dan dadu2 anda benar, namun nilai dadu dan dadu3 salah")

            elif tebak != jenis and t1 == dadu1 and t2 != dadu2 and t3 == dadu3:
                print("tebakan angka dadu1 dan dadu3 anda benar, namun nilai dadu dan dadu2 salah")

            elif tebak != jenis and t1 != dadu1 and t2 == dadu2 and t3 == dadu3:
                print("tebakan angka dadu2 dan dadu3 anda benar, namun nilai dadu dan dadu1 salah")

            elif tebak == jenis and t1 == dadu1 and t2 == dadu2 and t3 != dadu3:
                print("tebakan nilai dadu, dadu1, dan dadu2 anda benar, namun dadu3 salah")

            elif tebak == jenis and t1 == dadu1 and t2 != dadu2 and t3 == dadu3:
                print("tebakan nilai dadu, dadu1, dan dadu3 anda benar, namun dadu2 salah")

            elif tebak == jenis and t1 != dadu1 and t2 == dadu2 and t3 == dadu3:
                print("tebakan nilai dadu, dadu2, dan dadu3 anda benar, namun dadu1 salah")

            elif tebak != jenis and t1 == dadu1 and t2 == dadu2 and t3 == dadu3:
                print("tebakan angka dadu anda benar, namun nilai dadu salah")

            elif tebak == jenis and t1 != dadu1 and t2 != dadu2 and t3 != dadu3:
                print("tebakan nilai dadu benar, namun angka dadu1, dadu2, dan dadu3 salah")

            else:
                print("tebakan anda salah, silahkan coba lagi")
        kesempatan -= 1

        print("")

    if kesempatan == 0:

        print("kesempatan anda habis!")
        print("nilai dadu adalah", jenis)
        print("angka dadu 1 adalah", dadu1)
        
        if jumlah_dadu >= 2:
            print("angka dadu 2 adalah", dadu2)

        if jumlah_dadu == 3:
            print("angka dadu 3 adalah", dadu3)

        print("total angka dadu adalah", total)

    print("==================================")

    ulang = input("apakah anda ingin bermain lagi? (y/n): ").lower()

    while ulang != "y" and ulang != "n":
        print("pilihan tidak tersedia!")
        ulang = input("masukkan y/n: ").lower()

    if ulang == "n":
        print("terima kasih telah bermain")
        break
