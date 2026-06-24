from django.db.models import Count
from rest_framework import viewsets

from .models import *
from .serializers import *
from .permissions import IsAdmin

print("<!---- Initializing Academics Views... -----!>")

# =========================
# STREAM
# =========================
class StreamViewSet(viewsets.ModelViewSet):
    queryset = Stream.objects.all()
    serializer_class = StreamSerializer
    permission_classes = [IsAdmin]


# =========================
# GRADE
# =========================
class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.select_related("school")
    serializer_class = GradeSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        # optimized for admin listing
        return Grade.objects.select_related("school").order_by("-created_at")


# =========================
# SUBJECT (IMPORTANT - OPTIMIZED)
# =========================
class SubjectViewSet(viewsets.ModelViewSet):
    serializer_class = SubjectSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        """
        Optimized queryset:
        - avoids N+1 queries
        - supports computed counts via annotation
        """

        return Subject.objects.select_related(
            "grade",
            "stream"
        ).annotate(
            chapter_count=Count("chapters", distinct=True),
            module_count=Count("chapters__modules", distinct=True)
        ).order_by("-created_at")


# =========================
# TEACHER PROFILE
# =========================
class TeacherProfileViewSet(viewsets.ModelViewSet):
    queryset = TeacherProfile.objects.select_related("user")
    serializer_class = TeacherProfileSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return TeacherProfile.objects.select_related("user").order_by("-created_at")


# =========================
# STUDENT PROFILE
# =========================
class StudentProfileViewSet(viewsets.ModelViewSet):
    queryset = StudentProfile.objects.select_related("user", "grade")
    serializer_class = StudentProfileSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return StudentProfile.objects.select_related("user", "grade").order_by("-created_at")


# =========================
# TEACHER ASSIGNMENT
# =========================
class TeacherAssignmentViewSet(viewsets.ModelViewSet):
    queryset = TeacherSubjectAssignment.objects.select_related(
        "teacher__user",
        "grade",
        "subject"
    )
    serializer_class = TeacherSubjectAssignmentSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return TeacherSubjectAssignment.objects.select_related(
            "teacher__user",
            "grade",
            "subject"
        ).order_by("-assigned_at")


# =========================
# STUDENT ENROLLMENT
# =========================
class StudentEnrollmentViewSet(viewsets.ModelViewSet):
    queryset = StudentSubjectEnrollment.objects.select_related(
        "student__user",
        "subject",
        "subject__grade",
        "subject__stream"
    )
    serializer_class = StudentEnrollmentSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return StudentSubjectEnrollment.objects.select_related(
            "student__user",
            "subject",
            "subject__grade",
            "subject__stream"
        ).order_by("-enrolled_at")
    
print("<!---- Initialized Academics Views -----!>")