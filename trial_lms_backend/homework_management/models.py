import uuid

from django.db import models
from django.conf import settings

from academics.models import (
    Grade,
    Subject
)

from content_management.models import Module

print("<!---- Initializing Homework_management models... ----!>")

class HomeworkRepository(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="homeworks"
    )

    module_name = models.CharField(
        max_length=255
    )

    homework_questions = models.JSONField()

    grade = models.ForeignKey(
        Grade,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    is_active = models.BooleanField(
        default=True
    )

    due_date = models.DateTimeField(
        null=True,
        blank=True
    )

## Student Submission

class HomeworkSubmission(models.Model):

    STATUS_CHOICES = (
        ("PENDING", "PENDING"),
        ("SUBMITTED", "SUBMITTED"),
        ("GRADED", "GRADED"),
    )

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    homework = models.ForeignKey(
        HomeworkRepository,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    answers = models.JSONField(
        default=dict
    )

    attachment = models.FileField(
        upload_to="homework_submissions/",
        blank=True,
        null=True
    )

    marks = models.IntegerField(
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    submitted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    graded_at = models.DateTimeField(
        null=True,
        blank=True
    )

    feedback = models.TextField(
        blank=True,
        default=""
    )

    class Meta:

        unique_together = (
            "homework",
            "student"
        )

        indexes = [
            models.Index(
                fields=[
                    "student",
                    "status"
                ]
            )
        ]

        
## HomeWork Report

class HomeworkReport(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    homework = models.OneToOneField(
        HomeworkRepository,
        on_delete=models.CASCADE
    )

    submitted_count = models.IntegerField(
        default=0
    )

    pending_count = models.IntegerField(
        default=0
    )

    generated_at = models.DateTimeField(
        auto_now=True
    )

print("<!---- Initialized Homework_management models!!! ----!>")