from rest_framework import serializers

from analytics_performance.models import (
    ResultReport
)


class ResultReportSerializer(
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

    module_name = (
        serializers.CharField(
            source="module.title",
            read_only=True
        )
    )

    assessment_title = (
        serializers.CharField(
            source="assessment.title",
            read_only=True
        )
    )

    class Meta:

        model = ResultReport

        fields = [
            "report_id",

            "student",
            "student_name",

            "school",

            "grade",
            "grade_name",

            "subject",
            "subject_name",

            "chapter",

            "module",
            "module_name",

            "assessment",
            "assessment_title",

            "result",
            "score",
            "total_marks",
            "percentage",
            "passed",

            "created_at"
        ]

        read_only_fields = [
            "report_id",
            "created_at"
        ]

