from django.utils import timezone

from notifications.models import (
    Notification
)


class NotificationService:

    @staticmethod
    def create_notification(
        *,
        student,
        title,
        message,
        notification_type,
        metadata=None,
        action_url=""
    ):
        """
        Create notification.
        """

        return (
            Notification.objects.create(
                student=student,
                title=title,
                message=message,
                notification_type=
                    notification_type,
                metadata=
                    metadata or {},
                action_url=
                    action_url
            )
        )

    @staticmethod
    def mark_as_read(
        notification
    ):
        """
        Mark notification read.
        """

        notification.is_read = True

        notification.read_at = (
            timezone.now()
        )

        notification.save(
            update_fields=[
                "is_read",
                "read_at"
            ]
        )

        return notification