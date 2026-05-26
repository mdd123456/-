from django.contrib import admin

from .models import Group, GroupMember


class GroupMemberInline(admin.TabularInline):
    model = GroupMember
    extra = 0
    autocomplete_fields = ("user",)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    ordering = ("-created_at",)
    list_display = ("name", "owner", "max_members", "created_at", "updated_at")
    list_filter = ("created_at",)
    search_fields = ("name", "owner__email", "owner__nickname")
    readonly_fields = ("created_at", "updated_at")
    inlines = (GroupMemberInline,)


@admin.register(GroupMember)
class GroupMemberAdmin(admin.ModelAdmin):
    ordering = ("-joined_at",)
    list_display = ("group", "user", "role", "joined_at", "last_read_time")
    list_filter = ("role", "joined_at")
    search_fields = ("group__name", "user__email", "user__nickname")
    readonly_fields = ("joined_at",)
