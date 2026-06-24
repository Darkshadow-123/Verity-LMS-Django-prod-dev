import uuid
from django.db import models
from django.conf import settings

from content_management.models import Module

print("<!---- Initializing assessment_management Model... ----!>")

class MCQPool(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="mcq_pool"
    )

    question = models.TextField()

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    correct_option = models.CharField(max_length=1)

    difficulty = models.CharField(
        max_length=20,
        default="medium"
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )

class Assessment(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="assessments"
    )

    title = models.CharField(max_length=255)

    total_questions = models.IntegerField(default=5)

    created_at = models.DateTimeField(auto_now_add=True)

class MCQBatch(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="batches"
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="mcq_batches"
    )

    questions = models.ManyToManyField(MCQPool)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("assessment", "student")

class StudentAttempt(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    batch = models.OneToOneField(
        MCQBatch,
        on_delete=models.CASCADE,
        related_name="attempt"
    )

    answers = models.JSONField()

    score = models.IntegerField(default=0)

    submitted_at = models.DateTimeField(auto_now_add=True)

class AssessmentSubmission(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="assessment_submissions"
    )

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    attempt = models.OneToOneField(
        StudentAttempt,
        on_delete=models.CASCADE,
        related_name="submission"
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    total_questions = models.IntegerField()

    correct_answers = models.IntegerField()

    score = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    passed = models.BooleanField(
        default=False
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        indexes = [
            models.Index(
                fields=[
                    "student",
                    "assessment"
                ]
            )
        ]

print("<!---- Initialized assessment_management Model... ----!>")