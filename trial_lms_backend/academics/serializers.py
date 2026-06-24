from rest_framework import serializers
from .models import (
    Stream,
    Grade,
    Subject,
    TeacherProfile,
    StudentProfile,
    TeacherSubjectAssignment,
    StudentSubjectEnrollment
)
print("<!---- Initializing Academics Serializers... -----!>")

# -------------------------
# STREAM
# -------------------------
class StreamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stream
        fields = [
            "id",
            "name",
            "description",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


# -------------------------
# GRADE
# -------------------------
class GradeSerializer(serializers.ModelSerializer):
    school_name = serializers.CharField(source="school.school_name", read_only=True)

    class Meta:
        model = Grade
        fields = [
            "id",
            "school",
            "school_name",
            "name",
            "description",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


# -------------------------
# SUBJECT (IMPORTANT ONE)
# -------------------------
class SubjectSerializer(serializers.ModelSerializer):
    # computed via model properties (NO DB extra fields)
    chapter_count = serializers.IntegerField(read_only=True)
    module_count = serializers.IntegerField(read_only=True)

    grade_name = serializers.CharField(source="grade.name", read_only=True)
    stream_name = serializers.CharField(source="stream.name", read_only=True)

    class Meta:
        model = Subject
        fields = [
            "id",
            "grade",
            "grade_name",
            "stream",
            "stream_name",
            "subject_code",
            "subject_name",
            "chapter_count",
            "module_count",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "chapter_count",
            "module_count",
            "created_at",
            "updated_at",
        ]


# -------------------------
# TEACHER PROFILE
# -------------------------
class TeacherProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = TeacherProfile
        fields = [
            "id",
            "user",
            "email",
            "employee_id",
            "designation",
            "experience_years",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]


# -------------------------
# STUDENT PROFILE
# -------------------------
class StudentProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source="user.email", read_only=True)
    grade_name = serializers.CharField(source="grade.name", read_only=True)

    class Meta:
        model = StudentProfile
        fields = [
            "id",
            "user",
            "email",
            "roll_number",
            "grade",
            "grade_name",
            "admission_number",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]


# -------------------------
# TEACHER ASSIGNMENT
# -------------------------
class TeacherSubjectAssignmentSerializer(serializers.ModelSerializer):
    teacher_email = serializers.EmailField(source="teacher.user.email", read_only=True)
    subject_name = serializers.CharField(source="subject.subject_name", read_only=True)
    grade_name = serializers.CharField(source="grade.name", read_only=True)

    class Meta:
        model = TeacherSubjectAssignment
        fields = [
            "id",
            "teacher",
            "teacher_email",
            "grade",
            "grade_name",
            "subject",
            "subject_name",
            "is_class_teacher",
            "assigned_at",
        ]
        read_only_fields = ["id", "assigned_at"]


# -------------------------
# STUDENT ENROLLMENT
# -------------------------
class StudentEnrollmentSerializer(serializers.ModelSerializer):
    student_email = serializers.EmailField(source="student.user.email", read_only=True)
    subject_name = serializers.CharField(source="subject.subject_name", read_only=True)

    class Meta:
        model = StudentSubjectEnrollment
        fields = [
            "id",
            "student",
            "student_email",
            "subject",
            "subject_name",
            "enrolled_at",
            "updated_at",
        ]
        read_only_fields = ["id", "enrolled_at", "updated_at"]

print("<!---- Initialized Academics Serializers... -----!>")