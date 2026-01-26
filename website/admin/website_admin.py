from django.contrib import admin
from website.models.website_models import *

@admin.register(domaine)
class DomaineAdmin(admin.ModelAdmin):
    list_display = ("id", "nom")
    search_fields = ("nom",)



@admin.register(Niveau)
class NiveauAdmin(admin.ModelAdmin):
    list_display = ("id", "nom", "ordre")
    ordering = ("ordre",)
    search_fields = ("nom",)



@admin.register(Ressource)
class RessourceAdmin(admin.ModelAdmin):
    list_display = ("id", "titre", "cours")
    list_filter = ("cours",)
    search_fields = ("titre",)


@admin.register(TypeActivite)
class TypeActiviteAdmin(admin.ModelAdmin):
    list_display = ("id", "nom")
    search_fields = ("nom",)


@admin.register(Activite)
class ActiviteAdmin(admin.ModelAdmin):
    list_display = ("id", "titre", "type_activite", "cours")
    list_filter = ("type_activite", "cours")
    search_fields = ("titre",)


@admin.register(Favoris)
class FavorisAdmin(admin.ModelAdmin):
    list_display = ("id", "utilisateur", "cours", "date")
    list_filter = ("date",)
    search_fields = ("utilisateur__user__username", "cours__titre")


@admin.register(Avis)
class AvisAdmin(admin.ModelAdmin):
    list_display = ("id", "utilisateur", "cours", "note")
    list_filter = ("note",)
    search_fields = ("utilisateur__user__username", "cours__titre")


@admin.register(Certificat)
class CertificatAdmin(admin.ModelAdmin):
    list_display = ("id", "utilisateur", "cours", "code", "date_obtention")
    search_fields = ("code", "utilisateur__user__username")

@admin.register(ModePaiement)
class ModePaiementAdmin(admin.ModelAdmin):
    list_display = ("id", "nom")
    search_fields = ("nom",)



@admin.register(MoyenPaiement)
class MoyenPaiementAdmin(admin.ModelAdmin):
    list_display = ("id", "nom")
    search_fields = ("nom",)



@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ("id", "utilisateur", "montant", "mode", "moyen", "statut", "date")
    list_filter = ("statut", "mode", "moyen", "date")
    search_fields = ("utilisateur__user__username",)
    ordering = ("-date",)
