from django.contrib import admin

from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):

    list_display = (
        "created_at",
        "user",
        "school",
        "action",
        "content_type",
        "object_repr",
    )

    search_fields = (
        "user__email",
        "object_repr",
        "object_id",
    )

    list_filter = (
        "action",
        "content_type",
        "school",
        "created_at",
    )

    ordering = ("-created_at",)

    readonly_fields = (
        "id",
        "created_at",
        "content_type",
        "object_id",
        "object_repr",
        "changes",
        "metadata",
        "user_agent",
    )

    list_select_related = (
        "user",
        "school",
        "content_type",
    )

    date_hierarchy = "created_at"

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False