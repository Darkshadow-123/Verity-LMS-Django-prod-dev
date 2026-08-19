from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from schools.models import SchoolUser

# Register your models here.
from .models import User

class SchoolUserInline(admin.TabularInline):
    model = SchoolUser
    extra = 1
    max_num = 1

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = [SchoolUserInline]

    list_display = (
        "email",
        "role",
        "phone_number",
        "is_verified",
        "is_active",
        "is_staff",
        "created_at",
    )

    search_fields = (
        "email",
        "username",
        "role",
        "phone_number",
    )

    list_filter = (
        "role",
        "is_verified",
        "is_active",
    )

    ordering = ("-created_at",)

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "phone_number")}),
        ("Permissions", {"fields": ("role", "is_verified", "is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "username",
                    "password1",
                    "password2",
                    "role",
                    "phone_number",
                    "is_verified",
                    "is_active",
                    "is_staff",
                ),
            },
        ),
    )