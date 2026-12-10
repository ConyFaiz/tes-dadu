def periksa_tebakan(tebak_jenis, tebak_angka, dadu, jenis):
    """Memeriksa tebakan, versi ringkas dari rangkaian elif di hakim.py.

    Mengembalikan (benar_semua, pesan).
    """
    jenis_benar = tebak_jenis == jenis
    salah_dadu = [i for i, (t, d) in enumerate(zip(tebak_angka, dadu)) if t != d]

    if jenis_benar and not salah_dadu:
        return True, f"Selamat! Nilai dadu {jenis} dan angka dadu benar."

    benar = []
    salah = []
    (benar if jenis_benar else salah).append("nilai dadu")
    for i, (t, d) in enumerate(zip(tebak_angka, dadu), start=1):
        (benar if t == d else salah).append(f"dadu {i}")

    if benar:
        return False, f"Benar: {', '.join(benar)}. Salah: {', '.join(salah)}."
    return False, "Tebakan anda salah, silahkan coba lagi."
