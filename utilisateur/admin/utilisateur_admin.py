from django.contrib import admin
from utilisateur.models.utilisateur_models import utilisateurprofile

@admin.register(utilisateurprofile)
class UtilisateurProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'role', 'numero_telephone', 'adresse' )
    search_fields = ('user__username', 'user__email', 'numero_telephone', 'adresse')
    list_filter = ('role',)
    raw_id_fields = ('user',)
