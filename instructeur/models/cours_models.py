from django.db import models
from instructeur.models.instructeur_models import instructeur
from base.models.standard_model import StandardModel

class module(models.Model):
    titre = models.CharField(max_length=150)
    description = models.TextField()

    def __str__(self):
        return self.titre


class cours(StandardModel):
    titre = models.CharField(max_length=150)
    description = models.TextField()
    contenu = models.TextField()
    module = models.ForeignKey(module, on_delete=models.CASCADE, related_name="cours")
    instructeur = models.ForeignKey(instructeur, on_delete=models.CASCADE,related_name="cours_enseignés")
    duree = models.PositiveIntegerField(help_text="Durée en minutes")
    prix = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    publié = models.BooleanField(default=False)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre
    
