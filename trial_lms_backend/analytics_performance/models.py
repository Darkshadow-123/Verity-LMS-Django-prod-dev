import uuid
from django.db import models
from django.conf import settings

from academics.models import (
    Grade,
    Subject,
)

from content_management.models import(
    Module,
    Chapter
)

from assessment_management.models import Assessment

print("<!---- Initializing analytics_performance Models... ----!>")
## Raw Score
class ResultReport(models.Model):

    report_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="result_reports"
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE)

    result = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    score = models.DecimalField(
    max_digits=5,
    decimal_places=2
)

total_marks = models.DecimalField(
    max_digits=5,
    decimal_places=2
)

percentage = models.DecimalField(
    max_digits=5,
    decimal_places=2
)

passed = models.BooleanField(
    default=False
)

## Monthly History

class PerformanceHistory(models.Model):

    performance_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE)

    report = models.ForeignKey(
        ResultReport,
        on_delete=models.CASCADE,
        related_name="performance_history"
    )

    result = models.IntegerField()

    submitted_at = models.DateTimeField(auto_now_add=True)

    modules_completed = models.IntegerField(
    default=0
    )

    lessons_completed = models.IntegerField(    
        default=0
    )

    homework_completed = models.IntegerField(
        default=0
    )

    completion_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

## Yearly Compressed JSON

class PastPerformanceHistory(models.Model):

    past_performance_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE)

    report = models.ForeignKey(ResultReport, on_delete=models.CASCADE)

    result = models.IntegerField()

    performance_snapshot = models.JSONField()  # compressed history

    created_at = models.DateTimeField(auto_now_add=True)

    

class StudentAnalytics(models.Model):

    student_analytics_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE)
    performance = models.ForeignKey(PerformanceHistory, on_delete=models.CASCADE)

    time_period = models.DateTimeField(auto_now_add=True)

    past_performances = models.JSONField(default=dict)

    average_score = models.DecimalField(
    max_digits=5,
    decimal_places=2,
    default=0
    )

    highest_score = models.IntegerField(
        default=0
    )

    lowest_score = models.IntegerField(
        default=0
    )

    improvement_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    strengths = models.JSONField(
        default=list
    )

    weaknesses = models.JSONField(
        default=list
    )


class ClassAnalytics(models.Model):

    class_analytics_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    students = models.ManyToManyField(settings.AUTH_USER_MODEL)

    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE)
    performance = models.ForeignKey(PerformanceHistory, on_delete=models.CASCADE)

    time_period = models.DateTimeField(auto_now_add=True)

    report = models.ForeignKey(ResultReport, on_delete=models.CASCADE)

    teacher = models.ForeignKey(
    "academics.TeacherProfile",
    on_delete=models.SET_NULL,
    null=True
    )


### For Pre-Computed Dashboard:

class StudentDashboard(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="dashboard_snapshots"
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    grade = models.ForeignKey(
        Grade,
        on_delete=models.CASCADE
    )

    overall_average = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    total_assessments = models.IntegerField(
        default=0
    )

    total_modules_completed = models.IntegerField(
        default=0
    )

    total_lessons_completed = models.IntegerField(
        default=0
    )

    total_homework_completed = models.IntegerField(
        default=0
    )

    completion_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    homework_submission_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    strengths = models.JSONField(
        default=list
    )

    weaknesses = models.JSONField(
        default=list
    )

    last_computed_at = models.DateTimeField(
        auto_now=True
    )

##Subject Dashboard Snapshot

class StudentSubjectDashboard(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    average_score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    total_tests = models.IntegerField(
        default=0
    )

    last_computed_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        unique_together = (
            "student",
            "subject"
        )

##Class Dashboard Snapshot

class ClassDashboard(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    grade = models.ForeignKey(
        Grade,
        on_delete=models.CASCADE
    )
    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        db_index=True
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    class_average = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    total_students = models.IntegerField(
        default=0
    )

    total_assessments = models.IntegerField(
        default=0
    )

    last_computed_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        unique_together = (
            "grade",
            "subject"
        )

print("<!---- Initialized analytics_performance Models!!! ----!>")