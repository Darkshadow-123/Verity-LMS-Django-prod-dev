import uuid

from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

from schools.models import School

print("<!---- Initializing Academics Models... -----!>")

class Stream(models.Model):

    class StreamType(models.TextChoices):
        SCIENCE = "SCIENCE", "Science"
        COMMERCE = "COMMERCE", "Commerce"
        HUMANITIES = "HUMANITIES", "Humanities"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(
        max_length=50,
        choices=StreamType.choices,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
class Grade(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="grades"
    )

    name = models.CharField(max_length=50)

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ("school", "name")

    def __str__(self):
        return f"{self.school.school_name} - {self.name}"\
        
class Subject(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    grade = models.ForeignKey(
        Grade,
        on_delete=models.CASCADE,
        related_name="subjects"
    )

    stream = models.ForeignKey(
        Stream,
        on_delete=models.PROTECT,
        related_name="subjects"
    )

    subject_code = models.CharField(max_length=20)

    subject_name = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("grade", "subject_code")

    def __str__(self):
        return self.subject_name
    
    ##Chapter count 

    @property
    def chapter_count(self):
        return self.chapters.count()

    ## Module Count
    @property
    def module_count(self):
        from content_management.models import Module
        return Module.objects.filter(chapter__subject=self).count()
    
class TeacherProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="teacher_profile"
    )

    employee_id = models.CharField(max_length=50, unique=True)

    designation = models.CharField(max_length=100)

    experience_years = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.user.email

class StudentProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student_profile"
    )

    roll_number = models.CharField(max_length=50)

    grade = models.ForeignKey(
        Grade,
        on_delete=models.PROTECT,
        related_name="students"
    )

    admission_number = models.CharField(max_length=50, unique=True)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["grade", "roll_number"],
                name="unique_roll_number_per_grade"
            )
        ]

    def __str__(self):
        return self.user.email    

class StudentSubjectEnrollment(models.Model):

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    enrolled_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(
    auto_now=True
    )

    class Meta:
        unique_together = ("student", "subject")

    def clean(self):

        existing_streams = set(
            StudentSubjectEnrollment.objects
            .filter(student=self.student)
            .values_list("subject__stream__name", flat=True)
        )

        current_stream = self.subject.stream.name

        # Allow first enrollment
        if not existing_streams:
            return

        # Enforce single stream rule
        if current_stream not in existing_streams:
            raise ValidationError(
                "Student cannot mix multiple streams "
                "(Science / Commerce / Humanities)."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.subject}"


class TeacherSubjectAssignment(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    teacher = models.ForeignKey(
        "TeacherProfile",
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    grade = models.ForeignKey(
        "Grade",
        on_delete=models.CASCADE,
        related_name="teacher_assignments"
    )

    subject = models.ForeignKey(
        "Subject",
        on_delete=models.CASCADE,
        related_name="teacher_assignments"
    )

    is_class_teacher = models.BooleanField(
        default=False
    )

    assigned_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            "teacher",
            "grade",
            "subject"
        )

    def clean(self):

        # Ensure subject belongs to grade
        if self.subject.grade_id != self.grade_id:
            raise ValidationError(
                "Subject does not belong to selected grade"
            )

    def __str__(self):
        return (
            f"{self.teacher.user.email} → "
            f"{self.grade.name} → "
            f"{self.subject.subject_name}"
        )

print("<!---- Academics Models Initialized  -----!>")