from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import TeamMember


@admin.register(TeamMember)
class TeamMemberAdmin(ModelAdmin):
    list_display = ["name", "role", "order", "published"]
    list_editable = ["order", "published"]