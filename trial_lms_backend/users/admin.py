from django.contrib import admin

# Register your models here.
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):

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