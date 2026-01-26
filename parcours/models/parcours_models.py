from django.db import models
from utilisateur.models.utilisateur_models import utilisateurprofile
from base.models.standard_model import StandardModel
from django.contrib.auth import get_user_model

User = get_user_model()

class Domaine(models.Model):
    nom = models.CharField(max_length=100)

class Niveau(models.Model):
    nom = models.CharField(max_length=50)
    ordre = models.PositiveIntegerField()

class Parcours(models.Model):
    titre = models.CharField(max_length=150)
    description = models.TextField()
    domaine = models.ForeignKey(Domaine, on_delete=models.CASCADE)
    niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE)

class Newparcours(StandardModel):
    parcours = models.ForeignKey(Parcours, on_delete=models.CASCADE)
    utilisateur = models.ForeignKey(utilisateurprofile, on_delete=models.CASCADE)
    progression = models.FloatField(default=0.0)