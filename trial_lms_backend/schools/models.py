import uuid

from django.db import models
from django.conf import settings


print("<!---- Initializing School models... ----!>")
class School(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    school_code = models.CharField(
        max_length=30,
        unique=True,
        db_index=True
    )

    school_name = models.CharField(
        max_length=255
    )

    email = models.EmailField()

    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    address = models.TextField()

    district = models.CharField(
        max_length=100
    )

    city = models.CharField(
        max_length=100
    )

    state = models.CharField(
        max_length=100
    )

    pincode = models.CharField(
        max_length=10
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "schools"
        ordering = ["school_name"]

    def __str__(self):
        return f"{self.school_name} ({self.school_code})"
    
## implementing School User for mult-school RBAC  


class SchoolUser(models.Model):

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="users"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            "school",
            "user"
        )

print("<!---- Initialized School models!!! ----!>")