# content_management/filters.py

import django_filters

import django_filters

from .models import (
    Chapter,
    Module,
    LessonContent,
    LessonCompletion
)


class ChapterFilter(
    django_filters.FilterSet
):

    grade = django_filters.UUIDFilter(
        field_name="grade"
    )

    subject = django_filters.UUIDFilter(
        field_name="subject"
    )

    class Meta:
        model = Chapter

        fields = [
            "grade",
            "subject"
        ]


class ModuleFilter(
    django_filters.FilterSet
):

    chapter = django_filters.UUIDFilter()

    is_published = django_filters.BooleanFilter()

    class Meta:
        model = Module

        fields = [
            "chapter",
            "is_published"
        ]


class LessonFilter(
    django_filters.FilterSet
):

    module = django_filters.UUIDFilter()

    class Meta:
        model = LessonContent

        fields = ["module"]

class LessonCompletionFilter(
    django_filters.FilterSet
):

    class Meta:
        model = LessonCompletion

        fields = {
            "student": ["exact"],
            "is_completed": ["exact"]
        }