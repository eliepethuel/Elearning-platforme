from django.contrib import admin
from mentor.models.mentor_models import MentorModel


@admin.register(MentorModel)
class MentorAdmin(admin.ModelAdmin):
    list_display = ("id", "nom", "expertise", "user", "created_at")
    search_fields = ("nom", "expertise", "user__username")
    list_filter = ("expertise",)
