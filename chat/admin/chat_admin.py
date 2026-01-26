from django.contrib import admin
from chat.models.chat_models import Chat


@admin.register(Chat)
class ChatAdmin(admin.ModelAdmin):
    list_display = ("id", "expediteur", "receveur", "message", "lu")
    list_filter = ("lu",)
    search_fields = ("message", "expediteur__id", "receveur__id")
    list_editable = ("lu",)
    ordering = ("-id",)
