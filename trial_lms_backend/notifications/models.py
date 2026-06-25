from django.db import models

import uuid


class Notification(
    models.Model
):

    NOTIFICATION_TYPES = (
        (
            "HOMEWORK",
            "Homework"
        ),
        (
            "ASSESSMENT",
            "Assessment"
        ),
        (
            "CONTENT",
            "Content"
        ),
        (
            "SYSTEM",
            "System"
        ),
    )

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        "users.User",
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    title = models.CharField(
        max_length=255
    )

    message = models.TextField()

    notification_type = (
        models.CharField(
            max_length=50,
            choices=
                NOTIFICATION_TYPES
        )
    )

    is_read = models.BooleanField(
        default=False
    )

    read_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = (
        models.DateTimeField(
            auto_now_add=True
        )
    )

    updated_at = (
        models.DateTimeField(
            auto_now=True
        )
    )

    ##Adding Delivery Status

    DELIVERY_STATUS = (

        ("PENDING", "Pending"),

        ("SENT", "Sent"),

        ("FAILED", "Failed"),
    )

    delivery_status = (
        models.CharField(
            max_length=20,
            choices=DELIVERY_STATUS,
            default="PENDING"
        )
    )  

    metadata = models.JSONField(
        default=dict,
        blank=True
    )

    action_url = models.CharField(
        max_length=500,
        blank=True
    )

    class Meta:

        ordering = [
            "-created_at"
        ]

        indexes = [

            models.Index(
                fields=[
                    "student"
                ]
            ),

            models.Index(
                fields=[
                    "student",
                    "is_read"
                ]
            ),

            models.Index(
                fields=[
                    "notification_type"
                ]
            ),
        ]

    def __str__(
        self
    ):
        return (
            f"{self.title}"
        )
    

