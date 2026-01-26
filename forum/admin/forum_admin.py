from django.contrib import admin
from forum.models.forum_models import *

@admin.register(Forum)
class ForumAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'description', 'created_at', 'updated_at')
    search_fields = ('titre', 'description')
    list_filter = ('created_at',)

@admin.register(Sujet)
class SujetAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'forum', 'auteur', 'date')
    search_fields = ('titre', 'contenu', 'auteur__user__username')
    list_filter = ('date', 'forum')
    raw_id_fields = ('forum', 'auteur')

@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    list_display = ('id', 'sujet', 'auteur', 'texte', 'date')
    search_fields = ('texte', 'auteur__user__username', 'sujet__titre')
    list_filter = ('date', 'sujet')
    raw_id_fields = ('sujet', 'auteur')
