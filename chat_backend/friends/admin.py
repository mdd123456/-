from django.contrib import admin

from .models import Friendship


@admin.register(Friendship)
class FriendshipAdmin(admin.ModelAdmin):
    ordering = ("-created_at",)
    list_display = ("user1", "user2", "status", "created_at", "updated_at")
    list_filter = ("status", "created_at")
    search_fields = ("user1__email", "user1__nickname", "user2__email", "user2__nickname")
    readonly_fields = ("created_at", "updated_at")
