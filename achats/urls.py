from django.urls import path
from . import views

urlpatterns = [
    path("ajouter/", views.ajouter_achat, name="ajouter_achat"),
    path("historique/", views.historique, name="historique"),
    path("top-produit/", views.top_produit, name="top_produit"),
]
