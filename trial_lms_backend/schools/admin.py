from django.contrib import admin

from .models import School


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):

    list_display = (
        "school_code",
        "school_name",
        "city",
        "state",
        "is_active",
    )

    search_fields = (
        "school_name",
        "school_code",
    )

    list_filter = (
        "city",
        "state",
        "is_active",
    )