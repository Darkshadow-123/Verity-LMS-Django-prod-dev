from django.contrib import admin

from .models import (
    Chapter,
    Module,
    LessonContent,
    LessonCompletion,
    ModuleProgress,
    StudentDashboard,
    TeacherDashboard,
)

@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "grade",
        "subject",
        "chapter_number",
        "created_at",
    )

    search_fields = (
        "title",
        "subject__subject_name",
    )

    list_filter = (
        "grade",
        "subject",
    )

    ordering = (
        "grade",
        "chapter_number",
    )

@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "chapter",
        "module_number",
        "is_published",
        "published_at",
    )

    list_filter = (
        "is_published",
        "chapter__subject",
        "chapter__grade",
    )

    search_fields = ("title",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )

@admin.register(LessonContent)
class LessonContentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "module",
        "created_by",
        "created_at",
    )

    search_fields = (
        "title",
        "module__title",
    )

    list_filter = (
        "created_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

@admin.register(LessonCompletion)
class LessonCompletionAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "module",
        "is_started",
        "is_completed",
        "progress_percentage",
    )

    list_filter = (
        "is_started",
        "is_completed",
    )

    search_fields = (
        "student__email",
        "module__title",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

@admin.register(ModuleProgress)
class ModuleProgressAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "module",
        "progress_percentage",
        "is_completed",
        "time_spent_minutes",
    )

    list_filter = (
        "is_completed",
    )

    search_fields = (
        "student__email",
        "module__title",
    )

@admin.register(StudentDashboard)
class StudentDashboardAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "completion_rate",
        "completed_lessons",
        "pending_lessons",
    )

@admin.register(TeacherDashboard)
class TeacherDashboardAdmin(admin.ModelAdmin):

    list_display = (
        "teacher",
        "modules_published",
        "students_impacted",
        "average_completion_rate",
    )