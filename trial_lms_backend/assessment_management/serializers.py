# assessment_management/serializers.py

from rest_framework import serializers

from .models import (
    MCQPool,
    Assessment,
    MCQBatch,
    StudentAttempt,
    AssessmentSubmission
)

print("<!---- Initializing assessment_management serializers... ----!>")

class MCQPoolSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = MCQPool

        fields = (
            "id",
            "module",
            "question",
            "option_a",
            "option_b",
            "option_c",
            "option_d",
            "correct_option",
            "difficulty",
            "created_by",
        )

        read_only_fields = (
            "id",
            "created_by",
        )

    def validate_correct_option(
        self,
        value
    ):

        if value not in ["A", "B", "C", "D"]:
            raise serializers.ValidationError(
                "Correct option must be A, B, C or D."
            )

        return value
    
## student MCQ serializer:

class StudentMCQSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = MCQPool

        fields = (
            "id",
            "question",
            "option_a",
            "option_b",
            "option_c",
            "option_d",
        )

##Assessment serializer

class AssessmentSerializer(
    serializers.ModelSerializer
):

    module_title = serializers.CharField(
        source="module.title",
        read_only=True
    )

    class Meta:

        model = Assessment

        fields = (
            "id",
            "module",
            "module_title",
            "title",
            "total_questions",
            "created_at",
        )

        read_only_fields = (
            "id",
            "created_at",
        )

    def validate_total_questions(
        self,
        value
    ):

        if value <= 0:
            raise serializers.ValidationError(
                "Total questions must be greater than 0."
            )

        return value
    
##MCQ batch serializer
class MCQBatchSerializer(
    serializers.ModelSerializer
):

    student_email = serializers.EmailField(
        source="student.email",
        read_only=True
    )

    assessment_title = serializers.CharField(
        source="assessment.title",
        read_only=True
    )

    class Meta:

        model = MCQBatch

        fields = (
            "id",
            "assessment",
            "assessment_title",
            "student",
            "student_email",
            "questions",
            "created_at",
        )

        read_only_fields = (
            "id",
            "created_at",
        )

## student batch serializer
class StudentBatchSerializer(
    serializers.ModelSerializer
):

    questions = StudentMCQSerializer(
        many=True,
        read_only=True
    )

    class Meta:

        model = MCQBatch

        fields = (
            "id",
            "assessment",
            "questions",
            "created_at",
        )

## student Attempt serializer
class StudentAttemptSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = StudentAttempt

        fields = (
            "id",
            "batch",
            "answers",
            "score",
            "submitted_at",
        )

        read_only_fields = (
            "id",
            "score",
            "submitted_at",
        )

    def validate_answers(
        self,
        value
    ):

        if not isinstance(value, dict):
            raise serializers.ValidationError(
                "Answers must be a JSON object."
            )

        return value

    def validate(
        self,
        attrs
    ):

        batch = attrs.get("batch")

        if hasattr(batch, "attempt"):
            raise serializers.ValidationError(
                "Assessment already submitted."
            )

        return attrs
    
class AssessmentSubmissionSerializer(
    serializers.ModelSerializer
):

    assessment_title = serializers.CharField(
        source="assessment.title",
        read_only=True
    )

    class Meta:

        model = AssessmentSubmission

        fields = (
            "id",
            "student",
            "assessment",
            "assessment_title",
            "attempt",
            "school",
            "total_questions",
            "correct_answers",
            "score",
            "percentage",
            "passed",
            "submitted_at",
        )

        read_only_fields = (
            "id",
            "student",
            "assessment",
            "attempt",
            "school",
            "total_questions",
            "correct_answers",
            "score",
            "percentage",
            "passed",
            "submitted_at",
        )

print("<!---- Initialized assessment_management serializers!!! ----!>")