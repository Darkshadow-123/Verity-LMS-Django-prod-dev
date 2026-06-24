from django.db import models
from django.core.exceptions import ValidationError
import uuid

from django.conf import settings

print("<!---- Initializing content_management models... ----!>")


## Chapter Models
class Chapter(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    grade = models.ForeignKey(
        "academics.Grade",
        on_delete=models.CASCADE,
        related_name="chapters",
        db_index=True
    )

    subject = models.ForeignKey(
        "academics.Subject",
        on_delete=models.CASCADE,
        related_name="chapters",
        db_index=True
    )

    title = models.CharField(
        max_length=255
    )

    chapter_number = models.PositiveIntegerField()

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["chapter_number"]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "grade",
                    "subject",
                    "chapter_number"
                ],
                name="unique_chapter_per_subject"
            )
        ]

        indexes = [
            models.Index(
                fields=[
                    "grade",
                    "subject"
                ]
            )
        ]

    def clean(self):

        if self.subject.grade_id != self.grade_id:
            raise ValidationError(
                "Subject must belong to selected grade"
            )

    def __str__(self):
        return self.title
    
##Module 

class Module(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE,
        related_name="modules",
        db_index=True
    )

    title = models.CharField(
        max_length=255
    )

    module_number = models.PositiveIntegerField()

    is_published = models.BooleanField(
        default=False,
        db_index=True
    )

    is_published = models.BooleanField(
        default=False,
        db_index=True
    )

    published_at = models.DateTimeField(
        null=True,
        blank=True
    )

    published_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="published_modules"
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["module_number"]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "chapter",
                    "module_number"
                ],
                name="unique_module_per_chapter"
            )
        ]

        indexes = [
            models.Index(
                fields=[
                    "chapter",
                    "is_published"
                ]
            )
        ]

    def __str__(self):
        return self.title
    

##LessonContent
class LessonContent(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    module = models.OneToOneField(
        Module,
        on_delete=models.CASCADE,
        related_name="lesson"
    )

    title = models.CharField(
        max_length=255
    )

    content = models.JSONField()

    extra_notes = models.JSONField(
        blank=True,
        null=True
    )

    pdf_file = models.FileField(
        upload_to="lesson_pdfs/",
        blank=True,
        null=True
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_lessons"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["title"]

    def __str__(self):
        return self.title
    
## Lesson Completion


class LessonCompletion(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="lesson_completions"
    )

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="completions"
    )

    is_started = models.BooleanField(
        default=False,
        db_index=True
    )

    is_completed = models.BooleanField(
        default=False,
        db_index=True
    )

    progress_percentage = models.PositiveSmallIntegerField(
        default=0
    )

    started_at = models.DateTimeField(
        null=True,
        blank=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "student",
                    "module"
                ],
                name="unique_student_module_progress"
            )
        ]

        indexes = [
            models.Index(
                fields=[
                    "student",
                    "is_completed"
                ]
            ),
            models.Index(
                fields=[
                    "module",
                    "is_completed"
                ]
            )
        ]

##Module Progress

class ModuleProgress(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="module_progress"
    )

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="progress_records"
    )

    progress_percentage = models.PositiveIntegerField(
        default=0
    )

    lessons_viewed = models.PositiveIntegerField(
        default=0
    )

    time_spent_minutes = models.PositiveIntegerField(
        default=0
    )

    last_accessed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    is_completed = models.BooleanField(
        default=False
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        unique_together = (
            "student",
            "module"
        )


class StudentDashboard(models.Model):

    student = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    completed_lessons = models.IntegerField(
        default=0
    )

    pending_lessons = models.IntegerField(
        default=0
    )

    completion_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

class TeacherDashboard(models.Model):

    teacher = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    modules_published = models.IntegerField(
        default=0
    )

    students_impacted = models.IntegerField(
        default=0
    )

    average_completion_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

print("<!---- Initialized content_management models!!!  ----!>")
    