from django.utils import timezone

from rest_framework import (
    mixins,
    status,
    viewsets
)

from rest_framework.decorators import (
    action
)

from rest_framework.permissions import (
    IsAuthenticated
)

from rest_framework.response import (
    Response
)

from notifications.models import (
    Notification
)

from notifications.serializers import (
    NotificationListSerializer,
    NotificationDetailSerializer
)

class NotificationViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet
):
    """
    Student notification center.
    """

    permission_classes = (
        IsAuthenticated,
    )

    def get_queryset(self):

        return (
            Notification.objects
            .filter(
                student=self.request.user
            )
            .only(
                "id",
                "title",
                "message",
                "notification_type",
                "is_read",
                "read_at",
                "created_at",
                "action_url",
                "delivery_status"
            )
        )

    def get_serializer_class(self):

        if self.action == "retrieve":
            return (
                NotificationDetailSerializer
            )

        return (
            NotificationListSerializer
        )

## Mark Single Read   
    @action(
        detail=True,
        methods=["post"]
    )
    def mark_read(
        self,
        request,
        pk=None
    ):

        notification = (
            self.get_object()
        )

        if not notification.is_read:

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

        return Response(
            {
                "detail":
                "Notification marked read."
            }
        )


###Mark All Read
    @action(
        detail=False,
        methods=["post"]
    )
    def mark_all_read(
        self,
        request
    ):

        updated = (
            self.get_queryset()
            .filter(
                is_read=False
            )
            .update(
                is_read=True,
                read_at=timezone.now()
            )
        )

        return Response(
            {
                "detail":
                "Notifications updated.",

                "count":
                updated
            }
        )
    
## Unread Count

    @action(
        detail=False,
        methods=["get"]
    )
    def unread_count(
        self,
        request
    ):

        count = (
            self.get_queryset()
            .filter(
                is_read=False
            )
            .count()
        )

        return Response(
            {
                "unread_count":
                count
            }
        )