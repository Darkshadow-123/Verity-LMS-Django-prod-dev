from django.contrib import admin

from notifications.models import (
    Notification
)


@admin.register(Notification)
class NotificationAdmin(
    admin.ModelAdmin
):

    list_display = (
        "title",
        "student",
        "notification_type",
        "is_read",
        "delivery_status",
        "created_at",
    )

    list_filter = (
        "notification_type",
        "is_read",
        "delivery_status",
        "created_at",
    )

    search_fields = (
        "title",
        "message",
        "student__email",
        "student__first_name",
        "student__last_name",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
        "read_at",
    )

    ordering = (
        "-created_at",
    )

    date_hierarchy = (
        "created_at"
    )