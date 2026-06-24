from rest_framework import serializers

from analytics_performance.models import (
    StudentDashboard,
    StudentSubjectDashboard,
    ClassDashboard
)


class StudentDashboardSerializer(
    serializers.ModelSerializer
):

    grade_name = serializers.CharField(
        source="grade.name",
        read_only=True
    )

    class Meta:
        model = StudentDashboard

        fields = "__all__"


class StudentSubjectDashboardSerializer(
    serializers.ModelSerializer
):

    subject_name = serializers.CharField(
        source="subject.subject_name",
        read_only=True
    )

    class Meta:
        model = StudentSubjectDashboard

        fields = "__all__"


class ClassDashboardSerializer(
    serializers.ModelSerializer
):

    grade_name = serializers.CharField(
        source="grade.name",
        read_only=True
    )

    subject_name = serializers.CharField(
        source="subject.subject_name",
        read_only=True
    )

    class Meta:
        model = ClassDashboard

        fields = "__all__"