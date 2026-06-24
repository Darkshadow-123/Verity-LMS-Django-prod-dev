import uuid

from django.conf import settings
from django.contrib.contenttypes.models import ContentType
from django.db import models


class AuditLog(models.Model):

    class Actions(models.TextChoices):
        CREATE = "CREATE", "Create"
        UPDATE = "UPDATE", "Update"
        DELETE = "DELETE", "Delete"
        PUBLISH = "PUBLISH", "Publish"
        LOGIN = "LOGIN", "Login"
        LOGOUT = "LOGOUT", "Logout"
        SUBMIT = "SUBMIT", "Submit"
        VIEW = "VIEW", "View"
        START = "START", "Start"
        COMPLETE = "COMPLETE", "Complete"
        DOWNLOAD = "DOWNLOAD", "Download"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs"
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        related_name="audit_logs"
    )

    action = models.CharField(
        max_length=20,
        choices=Actions.choices,
        db_index=True
    )

    content_type = models.ForeignKey(
        ContentType,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    object_id = models.CharField(
        max_length=255,
        db_index=True
    )

    object_repr = models.CharField(
        max_length=500,
        blank=True
    )

    changes = models.JSONField(
        default=dict,
        blank=True
    )

    metadata = models.JSONField(
        default=dict,
        blank=True
    )

    user_agent = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True
    )

    class Meta:
        ordering = ["-created_at"]

        indexes = [
            models.Index(
                fields=["school", "-created_at"]
            ),
            models.Index(
                fields=["user", "-created_at"]
            ),
            models.Index(
                fields=["action"]
            ),
            models.Index(
                fields=["content_type", "object_id"]
            ),
        ]

    def __str__(self):
        return (
            f"{self.action} | "
            f"{self.object_repr} | "
            f"{self.created_at}"
        )