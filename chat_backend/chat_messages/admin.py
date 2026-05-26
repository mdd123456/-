from django.contrib import admin

from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    ordering = ("-timestamp",)
    list_display = (
        "sender",
        "receiver_type",
        "receiver_id",
        "message_type",
        "is_read",
        "is_deleted",
        "timestamp",
        "content_preview",
    )
    list_filter = ("receiver_type", "message_type", "is_read", "is_deleted", "timestamp")
    search_fields = ("sender__email", "sender__nickname", "receiver_id", "content", "file_name")
    readonly_fields = ("timestamp",)
    date_hierarchy = "timestamp"

    @admin.display(description="内容预览")
    def content_preview(self, obj):
        if not obj.content:
            return ""
        return obj.content[:60]
