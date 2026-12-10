def baca_tebakan(post, jumlah_dadu):
    """Membaca dan memvalidasi tebakan pemain, versi web dari tebak_dadu() di cony.py.

    Mengembalikan (jenis, daftar angka tebakan, pesan error).
    Kalau ada yang tidak valid: jenis dan angka bernilai None, error berisi pesan.
    """
    jenis = post.get("jenis", "").lower()
    if jenis not in ("ganjil", "genap"):
        return None, None, "Pilih ganjil atau genap."

    angka = []
    for i in range(1, jumlah_dadu + 1):
        try:
            n = int(post.get(f"dadu{i}", ""))
        except ValueError:
            return None, None, "Input harus berupa angka"

        if not 1 <= n <= 6:
            return None, None, "Angka harus antara 1 sampai 6"
        angka.append(n)

    return jenis, angka, None
