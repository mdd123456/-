from django.contrib import admin

from .models import AISession, AIMessage


class AIMessageInline(admin.TabularInline):
    model = AIMessage
    extra = 0
    readonly_fields = ("created_at",)


@admin.register(AISession)
class AISessionAdmin(admin.ModelAdmin):
    ordering = ("-updated_at",)
    list_display = ("user", "title", "created_at", "updated_at", "message_count")
    list_filter = ("created_at", "updated_at")
    search_fields = ("user__email", "user__nickname", "title")
    readonly_fields = ("created_at", "updated_at")
    inlines = (AIMessageInline,)

    @admin.display(description="消息数")
    def message_count(self, obj):
        return obj.messages.count()


@admin.register(AIMessage)
class AIMessageAdmin(admin.ModelAdmin):
    ordering = ("-created_at",)
    list_display = ("session", "role", "created_at", "content_preview")
    list_filter = ("role", "created_at")
    search_fields = ("session__title", "session__user__email", "content")
    readonly_fields = ("created_at",)

    @admin.display(description="内容预览")
    def content_preview(self, obj):
        if not obj.content:
            return ""
        return obj.content[:60]
