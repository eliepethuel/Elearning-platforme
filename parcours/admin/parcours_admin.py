from django.contrib import admin
from  parcours.models.parcours_models import *


@admin.register(Domaine)
class DomaineAdmin(admin.ModelAdmin):
    list_display = ("id", "nom")
    search_fields = ("nom",)



@admin.register(Niveau)
class NiveauAdmin(admin.ModelAdmin):
    list_display = ("id", "nom", "ordre")
    ordering = ("ordre",)
    search_fields = ("nom",)


@admin.register(Parcours)
class ParcoursAdmin(admin.ModelAdmin):
    list_display = ("id", "titre", "domaine", "niveau")
    list_filter = ("domaine", "niveau")
    search_fields = ("titre", "description")



@admin.register(Newparcours)
class NewparcoursAdmin(admin.ModelAdmin):
    list_display = ("id", "utilisateur", "parcours", "progression", "created_at")
    list_filter = ("parcours",)
    search_fields = ("utilisateur__user__username", "parcours__titre")
    ordering = ("-created_at",)
