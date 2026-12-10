import random

MAX_KESEMPATAN = 3


def lempar_dadu(jumlah_dadu):
    """Mengacak dadu, versi web dari acak_dadu() di fitri.py.

    Mengembalikan (daftar angka dadu, total, "ganjil"/"genap").
    """
    dadu = [random.randint(1, 6) for _ in range(jumlah_dadu)]
    total = sum(dadu)
    jenis = "genap" if total % 2 == 0 else "ganjil"
    return dadu, total, jenis
