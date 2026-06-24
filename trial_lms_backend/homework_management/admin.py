from django.contrib import admin

from .models import (
    HomeworkRepository,
    HomeworkSubmission,
    HomeworkReport
)

@admin.register(
    HomeworkRepository
)
class HomeworkRepositoryAdmin(
    admin.ModelAdmin
):

    list_display = (
        "module_name",
        "grade",
        "subject",
        "created_by",
        "created_at"
    )

    search_fields = (
        "module_name",
    )

    list_filter = (
        "grade",
        "subject"
    )

    ordering = (
        "-created_at",
    )

##Submission
@admin.register(
    HomeworkSubmission
)
class HomeworkSubmissionAdmin(
    admin.ModelAdmin
):

    list_display = (
        "student",
        "homework",
        "status",
        "marks",
        "submitted_at"
    )

    search_fields = (
        "student__username",
    )

    list_filter = (
        "status",
    )

    ordering = (
        "-submitted_at",
    )

    autocomplete_fields = (
        "student",
        "homework"
    )

@admin.register(
    HomeworkReport
)
class HomeworkReportAdmin(
    admin.ModelAdmin
):

    list_display = (
        "homework",
        "submitted_count",
        "pending_count",
        "generated_at"
    )

    ordering = (
        "-generated_at",
    )