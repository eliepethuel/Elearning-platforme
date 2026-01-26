from django.db import models
from base.models.standard_model import StandardModel

class instructeur(StandardModel):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    biographie = models.TextField()
    experience = models.IntegerField()

    def __str__(self):
        return self.nom
    
