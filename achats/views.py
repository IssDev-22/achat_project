from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from django.db.models import Count, Sum
from .models import Produit, Achat
from .forms import ProduitForm, AchatForm

# 1️⃣ Ajouter un produit et un achat
def ajouter_achat(request):
    if request.method == "POST":
        produit_form = ProduitForm(request.POST)
        achat_form = AchatForm(request.POST)
        if produit_form.is_valid():
            produit = produit_form.save()
            if achat_form.is_valid():
                achat = achat_form.save(commit=False)
                achat.produit = produit
                achat.save()
                return redirect("historique")
    else:
        produit_form = ProduitForm()
        achat_form = AchatForm()
    return render(request, "achats/ajouter_achat.html", {
        "produit_form": produit_form,
        "achat_form": achat_form
    })

# 2️⃣ Historique des achats
def historique(request):
    achats = Achat.objects.select_related("produit").order_by("-date_achat")
    total_depense = sum([achat.produit.prix for achat in achats])
    return render(request, "achats/historique.html", {
        "achats": achats,
        "total_depense": total_depense
    })

# 3️⃣ Top produit
def top_produit(request):
    top = (
        Achat.objects.values("produit__nom")
        .annotate(nombre_achats=Count("id"))
        .order_by("-nombre_achats")
        .first()
    )
    return render(request, "achats/top_produit.html", {"top": top})
