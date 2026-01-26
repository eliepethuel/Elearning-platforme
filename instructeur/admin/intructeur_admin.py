from django.contrib import admin
from instructeur.models.instructeur_models import instructeur

@admin.register(instructeur)
class instructeurAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom', 'prenom', 'email', 'experience')
    search_fields = ('nom', 'prenom', 'email')
    list_filter = ('experience',)

