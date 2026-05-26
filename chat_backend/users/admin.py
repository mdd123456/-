from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User, VerificationCode


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    ordering = ("-date_joined",)
    list_display = (
        "email",
        "nickname",
        "is_staff",
        "is_superuser",
        "is_active",
        "is_online",
        "last_online",
        "date_joined",
    )
    list_filter = ("is_staff", "is_superuser", "is_active", "is_online")
    search_fields = ("email", "nickname")

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("个人信息", {"fields": ("nickname", "avatar", "public_key")}),
        ("权限", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("重要日期", {"fields": ("last_login", "date_joined", "last_online")}),
    )

    add_fieldsets = (
        (None, {"fields": ("email", "nickname", "password1", "password2")}),
        ("权限", {"fields": ("is_staff", "is_superuser", "is_active")}),
    )

    readonly_fields = ("date_joined", "last_login", "last_online")


@admin.register(VerificationCode)
class VerificationCodeAdmin(admin.ModelAdmin):
    ordering = ("-created_at",)
    list_display = ("email", "code", "purpose", "created_at", "expires_at", "is_used", "is_valid_display")
    list_filter = ("purpose", "is_used", "created_at")
    search_fields = ("email", "code")
    readonly_fields = ("created_at", "expires_at")

    @admin.display(boolean=True, description="是否有效")
    def is_valid_display(self, obj):
        return obj.is_valid
