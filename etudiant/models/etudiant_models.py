from django.db import models
from base.models.standard_model import StandardModel

class etudiantmodels(StandardModel):
    nom = models.CharField(max_length=30)
    prenom = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    date_naissance = models.DateField()
    niveau = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.prenom} {self.nom}"