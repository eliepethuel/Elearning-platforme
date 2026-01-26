from django.db import models
from django.contrib.auth.models import User
from utilisateur.models.utilisateur_models import utilisateurprofile
from base.models.standard_model import StandardModel


class Forum(StandardModel):
    titre = models.CharField(max_length=200)
    description = models.TextField()

class Sujet(models.Model):
    forum = models.ForeignKey(Forum, on_delete=models.CASCADE)
    auteur = models.ForeignKey(utilisateurprofile, on_delete=models.CASCADE)
    titre = models.CharField(max_length=255)
    contenu = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

class Commentaire(models.Model):
    sujet = models.ForeignKey(Sujet, on_delete=models.CASCADE, related_name="commentaires")
    auteur = models.ForeignKey(utilisateurprofile, on_delete=models.CASCADE)
    texte = models.TextField()
    date = models.DateTimeField(auto_now_add=True)


class Meta :
        verbose_name ="Forum"
        verbose_name_plural ="Forums"