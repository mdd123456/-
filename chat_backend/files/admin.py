from django.contrib import admin

from .models import FileRecord


@admin.register(FileRecord)
class FileRecordAdmin(admin.ModelAdmin):
    ordering = ("-created_at",)
    list_display = (
        "file_name",
        "file_size",
        "sender",
        "receiver_type",
        "receiver_id",
        "is_encrypted",
        "is_deleted",
        "downloaded_count",
        "created_at",
    )
    list_filter = ("receiver_type", "is_encrypted", "is_deleted", "created_at")
    search_fields = ("file_name", "file_hash", "sender__email", "sender__nickname", "receiver_id")
    readonly_fields = ("created_at", "updated_at")
