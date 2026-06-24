from rest_framework import serializers

from analytics_performance.models import (
    StudentAnalytics,
    ClassAnalytics
)


class StudentAnalyticsSerializer(
    serializers.ModelSerializer
):

    student_name = (
        serializers.CharField(
            source=(
                "student.get_full_name"
            ),
            read_only=True
        )
    )

    class Meta:

        model = (
            StudentAnalytics
        )

        fields = [
            "student_analytics_id",

            "student",
            "student_name",

            "grade",
            "subject",
            "chapter",
            "module",

            "assessment",

            "average_score",
            "highest_score",
            "lowest_score",

            "improvement_percentage",

            "strengths",
            "weaknesses",

            "time_period"
        ]

        read_only_fields = [
            "student_analytics_id",
            "time_period"
        ]


class ClassAnalyticsSerializer(
    serializers.ModelSerializer
):

    grade_name = (
        serializers.CharField(
            source="grade.name",
            read_only=True
        )
    )

    subject_name = (
        serializers.CharField(
            source=(
                "subject.subject_name"
            ),
            read_only=True
        )
    )

    class Meta:

        model = (
            ClassAnalytics
        )

        fields = [
            "class_analytics_id",

            "school",

            "grade",
            "grade_name",

            "subject",
            "subject_name",

            "module",

            "assessment",

            "teacher",

            "time_period"
        ]

        read_only_fields = [
            "class_analytics_id",
            "time_period"
        ]