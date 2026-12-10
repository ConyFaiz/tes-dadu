from django.shortcuts import redirect, render

from ..lempar import MAX_KESEMPATAN
from ..periksa import periksa_tebakan
from ..tebakan import baca_tebakan


def main(request):
    """Halaman tebak: 3 kesempatan, lalu hasil. Versi web dari alur di hakim.py."""
    game = request.session.get("game")
    if not game:
        return redirect("index")

    pesan = None
    selesai = False
    menang = False

    if request.method == "POST" and game["kesempatan"] > 0:
        jenis, angka, error = baca_tebakan(request.POST, game["jumlah"])

        if error:
            pesan = error  # tebakan tidak valid: kesempatan tidak berkurang
        else:
            menang, pesan = periksa_tebakan(jenis, angka, game["dadu"], game["jenis"])
            game["kesempatan"] -= 1
            request.session["game"] = game
            selesai = menang or game["kesempatan"] == 0

    context = {
        "game": game,
        "pesan": pesan,
        "selesai": selesai,
        "menang": menang,
        "kesempatan_ke": MAX_KESEMPATAN - game["kesempatan"] + 1,
        "kolom": range(1, game["jumlah"] + 1),
    }
    return render(request, "dadu/main.html", context)
