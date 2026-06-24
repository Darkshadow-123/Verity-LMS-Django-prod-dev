from rest_framework import serializers

from .models import (
    HomeworkRepository,
    HomeworkSubmission,
    HomeworkReport
)

print("<!---- Initializing Homework_management Serializers.. ----!>")

## Homework Repository Serializer [Create homeWork ->module]
class HomeworkRepositorySerializer(
    serializers.ModelSerializer
):

    created_by_name = serializers.CharField(
        source="created_by.get_full_name",
        read_only=True
    )

    class Meta:
        model = HomeworkRepository

        fields = [
            "id",
            "module",
            "module_name",
            "homework_questions",
            "grade",
            "subject",
            "created_by",
            "created_by_name",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_by",
            "created_at",
            "created_by_name",
        ]

##Homework Submission Serializer [Student->submission]
class HomeworkSubmissionSerializer(
    serializers.ModelSerializer
):

    student_name = serializers.CharField(
        source="student.get_full_name",
        read_only=True
    )

    homework_title = serializers.CharField(
        source="homework.module_name",
        read_only=True
    )

    class Meta:
        model = HomeworkSubmission

        fields = [
            "id",
            "homework",
            "homework_title",
            "student",
            "student_name",
            "answers",
            "attachment",
            "marks",
            "status",
            "submitted_at",
            "graded_at",
        ]

        read_only_fields = [
            "id",
            "student",
            "student_name",
            "marks",
            "status",
            "submitted_at",
            "graded_at",
            "homework_title",
        ]


##Homework Grading Serializer
class HomeworkGradingSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = HomeworkSubmission

        fields = [
            "marks",
            "status",
            "graded_at",
        ]

        read_only_fields = [
            "graded_at",
        ]


##Homework Report Serializer
class HomeworkReportSerializer(
    serializers.ModelSerializer
):

    homework_name = serializers.CharField(
        source="homework.module_name",
        read_only=True
    )

    class Meta:
        model = HomeworkReport

        fields = [
            "id",
            "homework",
            "homework_name",
            "submitted_count",
            "pending_count",
            "generated_at",
        ]

        read_only_fields = [
            "generated_at",
        ]
## Detailed Report Serializer

class HomeworkReportDetailSerializer(
    serializers.ModelSerializer
):

    homework_name = serializers.CharField(
        source="homework.module_name",
        read_only=True
    )

    total_students = serializers.SerializerMethodField()

    submission_percentage = serializers.SerializerMethodField()

    class Meta:
        model = HomeworkReport

        fields = [
            "id",
            "homework",
            "homework_name",
            "submitted_count",
            "pending_count",
            "total_students",
            "submission_percentage",
            "generated_at",
        ]

    def get_total_students(self, obj):

        return (
            obj.submitted_count +
            obj.pending_count
        )

    def get_submission_percentage(self, obj):

        total = (
            obj.submitted_count +
            obj.pending_count
        )

        if total == 0:
            return 0

        return round(
            (obj.submitted_count / total) * 100,
            2
        )
    
print("<!---- Initialized Homework_management Serializers!!! ----!>")