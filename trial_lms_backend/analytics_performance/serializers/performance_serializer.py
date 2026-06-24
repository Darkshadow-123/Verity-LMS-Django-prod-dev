from rest_framework import serializers

from analytics_performance.models import (
    PerformanceHistory,
    PastPerformanceHistory
)


class PerformanceHistorySerializer(
    serializers.ModelSerializer
):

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

    class Meta:

        model = PerformanceHistory

        fields = [
            "performance_id",

            "student",
            "school",

            "subject",
            "subject_name",

            "module",
            "module_name",

            "assessment",

            "report",

            "result",

            "modules_completed",

            "lessons_completed",

            "homework_completed",

            "completion_rate",

            "submitted_at"
        ]

        read_only_fields = [
            "performance_id",
            "submitted_at"
        ]


class PastPerformanceHistorySerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = (
            PastPerformanceHistory
        )

        fields = "__all__"

        read_only_fields = [
            "past_performance_id",
            "created_at"
        ]