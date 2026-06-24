from rest_framework import serializers

from .models import (
    Chapter,
    Module,
    LessonContent,
    LessonCompletion,
    ModuleProgress
)

print("<!---- Initializing content_management Serializers... ----!>")

class ChapterSerializer(serializers.ModelSerializer):

    class Meta:
        model = Chapter
        fields = "__all__"
        read_only_fields = (
            "id",
            "created_at",
            "updated_at",
        )

    def validate(self, attrs):

        subject = attrs.get("subject")
        grade = attrs.get("grade")

        if subject.grade_id != grade.id:
            raise serializers.ValidationError(
                "Subject must belong to selected grade."
            )

        return attrs
    
class ModuleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Module
        fields = "__all__"

        read_only_fields = (
            "id",
            "created_at",
            "updated_at",
        )

class ModuleProgressSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = ModuleProgress

        fields = "__all__"

        read_only_fields = (
            "student",
        )

class LessonContentSerializer(
    serializers.ModelSerializer
):

    created_by_email = serializers.EmailField(
        source="created_by.email",
        read_only=True
    )

    class Meta:
        model = LessonContent

        fields = (
            "id",
            "module",
            "title",
            "content",
            "extra_notes",
            "pdf_file",
            "created_by",
            "created_by_email",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "created_by",
            "created_at",
            "updated_at",
        )

# content_management/serializers.py

class LessonCompletionSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = LessonCompletion

        fields = (
            "id",
            "student",
            "module",

            "is_started",
            "is_completed",

            "progress_percentage",

            "started_at",
            "completed_at",

            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "student",
            "created_at",
            "updated_at",
        )

print("<!---- Initialized content_management Serializers !!!----!>")