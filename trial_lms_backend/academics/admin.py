from django.contrib import admin

from .models import *


@admin.register(Stream)
class StreamAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "description"
    )

    search_fields = (
        "name",
    )

    ordering = ("name",)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "school",
        "created_at"
    )

    list_filter = (
        "school",
        "created_at"
    )

    search_fields = (
        "name",
        "school__school_name"
    )

    autocomplete_fields = (
        "school",
    )

    readonly_fields = (
        "created_at",
    )

    ordering = (
        "school",
        "name"
    )


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = (
        "subject_name",
        "subject_code",
        "grade",
        "stream",
        "chapter_count",
        "module_count"
    )

    list_filter = (
        "stream",
        "grade__school",
        "grade"
    )

    search_fields = (
        "subject_name",
        "subject_code",
        "grade__name"
    )

    autocomplete_fields = (
        "grade",
        "stream"
    )

    ordering = (
        "grade",
        "subject_name"
    )


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "employee_id",
        "designation",
        "experience_years"
    )

    list_filter = (
        "designation",
        "experience_years"
    )

    search_fields = (
        "user__email",
        "employee_id",
        "designation"
    )

    autocomplete_fields = (
        "user",
    )

    ordering = (
        "user__email",
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "roll_number",
        "admission_number",
        "grade"
    )

    list_filter = (
        "grade",
        "grade__school"
    )

    search_fields = (
        "user__email",
        "roll_number",
        "admission_number"
    )

    autocomplete_fields = (
        "user",
        "grade"
    )

    ordering = (
        "grade",
        "roll_number"
    )


@admin.register(TeacherSubjectAssignment)
class TeacherSubjectAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "teacher",
        "grade",
        "subject",
        "is_class_teacher",
        "assigned_at"
    )

    list_filter = (
        "is_class_teacher",
        "grade",
        "subject",
        "assigned_at"
    )

    search_fields = (
        "teacher__user__email",
        "subject__subject_name",
        "grade__name"
    )

    autocomplete_fields = (
        "teacher",
        "grade",
        "subject"
    )

    readonly_fields = (
        "assigned_at",
    )

    ordering = (
        "-assigned_at",
    )


@admin.register(StudentSubjectEnrollment)
class StudentSubjectEnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "subject",
        "enrolled_at"
    )

    list_filter = (
        "subject__stream",
        "subject",
        "enrolled_at"
    )

    search_fields = (
        "student__user__email",
        "subject__subject_name"
    )

    autocomplete_fields = (
        "student",
        "subject"
    )

    readonly_fields = (
        "enrolled_at",
    )

    ordering = (
        "-enrolled_at",
    )