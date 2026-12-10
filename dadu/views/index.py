from django.shortcuts import redirect, render

from ..lempar import MAX_KESEMPATAN, lempar_dadu


def index(request):
    """Halaman awal: pilih jumlah dadu (1-3), lalu dadu dilempar."""
    if request.method == "POST":
        try:
            jumlah = int(request.POST.get("jumlah_dadu", ""))
        except ValueError:
            jumlah = 0

        if 1 <= jumlah <= 3:
            dadu, total, jenis = lempar_dadu(jumlah)
            request.session["game"] = {
                "jumlah": jumlah,
                "dadu": dadu,
                "total": total,
                "jenis": jenis,
                "kesempatan": MAX_KESEMPATAN,
            }
            return redirect("main")

        return render(request, "dadu/index.html", {"error": "Pilih 1 sampai 3 dadu."})

    return render(request, "dadu/index.html")
