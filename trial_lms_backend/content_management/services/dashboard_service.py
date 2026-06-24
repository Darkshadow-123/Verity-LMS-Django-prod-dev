# services/dashboard_service.py

from django.db.models import Count

from content_management.models import (
    Chapter,
    Module,
    LessonCompletion,
    StudentDashboard,
    
)
## Admin Dashboard Views
def admin_dashboard():

    return {
        "chapters": Chapter.objects.count(),
        "modules": Module.objects.count(),
        "published_modules":
            Module.objects.filter(
                is_published=True
            ).count(),
        "lesson_completions":
            LessonCompletion.objects.filter(
                is_completed=True
            ).count()
    }

## student dashboard service

def get_student_dashboard(
    user
):
    dashboard = (
        StudentDashboard.objects
        .get(student=user)
    )

    return {
        "completed_lessons":
            dashboard.completed_lessons,

        "pending_lessons":
            dashboard.pending_lessons,

        "completion_rate":
            dashboard.completion_rate,
    }