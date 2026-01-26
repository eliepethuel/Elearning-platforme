from django.contrib import admin
from instructeur.models.cours_models import cours

@admin.register(cours)
class coursAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'module', 'instructeur', 'duree', 'prix', 'publié', 'date_creation')
    search_fields = ('titre', 'description', 'contenu', 'instructeur__nom')
    list_filter = ('module', 'instructeur', 'publié', 'date_creation')
    raw_id_fields = ('module', 'instructeur')
