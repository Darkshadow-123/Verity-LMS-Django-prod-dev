from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from schools.models import SchoolUser

# Register your models here.
from .models import User

class SchoolUserInline(admin.TabularInline):
    model = SchoolUser
    extra = 1

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = [SchoolUserInline]

    list_display = (
        "email",
        "role",
        "is_active",
        "is_staff",
        "created_at",
    )

    search_fields = (
        "email",
        "username",
        "role"
    )

    list_filter = (
        "role",
        "is_verified",
        "is_active",
    )

    ordering = ("-created_at",)