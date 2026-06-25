from rest_framework import serializers

from notifications.models import (
    Notification
)


class NotificationListSerializer(
    serializers.ModelSerializer
):
    """
    Used for notification listing.
    """

    class Meta:

        model = Notification

        fields = (
            "id",
            "title",
            "message",
            "notification_type",
            "is_read",
            "created_at",
            "action_url",
        )


class NotificationDetailSerializer(
    serializers.ModelSerializer
):
    """
    Detailed notification view.
    """

    class Meta:

        model = Notification

        fields = (
            "id",
            "title",
            "message",
            "notification_type",
            "is_read",
            "read_at",
            "delivery_status",
            "metadata",
            "action_url",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "student",
            "delivery_status",
            "created_at",
            "updated_at",
        )