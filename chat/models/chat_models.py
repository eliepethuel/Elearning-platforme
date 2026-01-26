from django.db import models
from utilisateur.models.utilisateur_models import utilisateurprofile
class Chat(models.Model):
    expediteur = models.ForeignKey("utilisateur.utilisateurprofile",on_delete=models.CASCADE,related_name="messages_envoyes")
    receveur = models.ForeignKey("utilisateur.utilisateurprofile",on_delete=models.CASCADE,related_name="messages_recus")
    message = models.TextField()
    lu = models.BooleanField(default=False)

    def __str__(self):
        return f"De {self.expediteur} à {self.receveur}"
