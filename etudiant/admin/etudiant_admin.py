from django.contrib import admin
from etudiant.models.etudiant_models import etudiantmodels

@admin.register(etudiantmodels)
class etudiantAdmin(admin.ModelAdmin):
    list_display = ('id', 'prenom', 'nom', 'email', 'date_naissance', 'niveau', 'created_at', 'updated_at')
    search_fields = ('prenom', 'nom', 'email', 'niveau')
    list_filter = ('niveau', 'date_naissance')
