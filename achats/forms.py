from django import forms
from .models import Produit, Achat

class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ["nom", "prix"]

class AchatForm(forms.ModelForm):
    class Meta:
        model = Achat
        fields = ["date_achat"]
        widgets = {
            "date_achat": forms.DateInput(attrs={"type": "date"})
        }

