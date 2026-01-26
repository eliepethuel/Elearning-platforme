from django.db import models
from base.models.standard_model import StandardModel
from django.contrib.auth import get_user_model


User = get_user_model()

class MentorModel(StandardModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nom = models.CharField(max_length=255)
    expertise = models.CharField(max_length=255)
    bio = models.TextField()

    def __str__(self):
        return self.nom