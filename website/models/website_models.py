from django.db import models
from utilisateur.models.utilisateur_models import utilisateurprofile
from parcours.models.parcours_models import Domaine
from instructeur.models.cours_models import cours
from django.contrib.auth import get_user_model

User = get_user_model()

class domaine(Domaine):
    pass

    def __str__(self):
        return self.nom


class Niveau(models.Model):
    nom = models.CharField(max_length=50)
    ordre = models.PositiveIntegerField()

    def __str__(self):
        return self.nom


class Ressource(models.Model):
    titre = models.CharField(max_length=150)
    fichier = models.FileField(upload_to="ressources/")
    cours = models.ForeignKey(cours, on_delete=models.CASCADE, related_name="ressources")

    def __str__(self):
        return self.titre


class TypeActivite(models.Model):
    nom = models.CharField(max_length=50)

    def __str__(self):
        return self.nom


class Activite(models.Model):
    titre = models.CharField(max_length=150)
    type_activite = models.ForeignKey(TypeActivite, on_delete=models.CASCADE)
    cours = models.ForeignKey(cours, on_delete=models.CASCADE)

    def __str__(self):
        return self.titre


class Favoris(models.Model):
    utilisateur = models.ForeignKey(utilisateurprofile, on_delete=models.CASCADE)
    cours = models.ForeignKey(cours, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)


class Avis(models.Model):
    utilisateur = models.ForeignKey(utilisateurprofile, on_delete=models.CASCADE)
    cours = models.ForeignKey(cours, on_delete=models.CASCADE)
    note = models.PositiveSmallIntegerField()
    commentaire = models.TextField()

    def __str__(self):
        return f"{self.utilisateur} - {self.note}/5"


class Certificat(models.Model):
    utilisateur = models.ForeignKey(utilisateurprofile, on_delete=models.CASCADE)
    cours = models.ForeignKey(cours, on_delete=models.CASCADE)
    date_obtention = models.DateTimeField(auto_now_add=True)
    code = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.code



class ModePaiement(models.Model):
    nom = models.CharField(max_length=50)

    def __str__(self):
        return self.nom


class MoyenPaiement(models.Model):
    nom = models.CharField(max_length=50)

    def __str__(self):
        return self.nom


class Paiement(models.Model):
    utilisateur = models.ForeignKey(utilisateurprofile, on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    mode = models.ForeignKey(ModePaiement, on_delete=models.CASCADE)
    moyen = models.ForeignKey(MoyenPaiement, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(
        max_length=20,
        choices=[("en_attente", "En attente"), ("paye", "Payé"), ("annule", "Annulé")],
        default="en_attente"
    )

    def __str__(self):
        return f"{self.Utilisateur} - {self.montant}"
