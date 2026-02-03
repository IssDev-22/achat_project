from django.db import models

# Create your models here.



class Produit(models.Model):
    nom = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nom

class Achat(models.Model):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    date_achat = models.DateField()
    
    def __str__(self):
        return f"{self.produit.nom} acheté le {self.date_achat}"
