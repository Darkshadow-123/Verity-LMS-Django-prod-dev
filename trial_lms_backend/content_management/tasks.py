"""
content_management/tasks.py

Background jobs for:

1. Teacher cache warming
2. Teacher cache invalidation
3. Student dashboard refresh
4. Module completion statistics
5. Lesson completion processing
6. Progress recalculation
7. Scheduled analytics generation

These tasks are intentionally idempotent and safe to retry.
"""

from celery import shared_task
import logging


from django.db import transaction
from django.db.models import Count

from content_management.services.cache_service import (
    CacheService
)

logger = logging.getLogger(__name__)


# ==========================================================
# Teacher Cache Tasks
# ==========================================================

## clear Cache
@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_jitter=True,
)
def refresh_teacher_content_cache_task(
    self,
    teacher_id
):
    """
    Production cache refresh workflow.

    Steps:
        1. Clear cache
        2. Rebuild cache
    """

    from users.models import User

    teacher = User.objects.get(
        pk=teacher_id
    )

    CacheService.clear_teacher_cache(
        teacher_id
    )

    CacheService.get_teacher_chapters(
        teacher
    )

    CacheService.get_teacher_modules(
        teacher
    )

    logger.info(
        "Teacher cache refreshed. teacher_id=%s",
        teacher_id
    )

    return {
        "teacher_id": teacher_id,
        "status": "cache_refreshed",
    }
# ==========================================================
# Student Dashboard Refresh
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def refresh_student_dashboard_task(
    self,
    student_id
):
    """
    Recalculate dashboard metrics.

    Trigger after:

    - lesson completion
    - lesson uncompletion
    - module completion

    Dashboard reads become O(1)
    because values are precomputed.
    """

    from users.models import User

    from content_management.models import (
        StudentDashboard,
        LessonCompletion
    )

    student = (
        User.objects
        .get(pk=student_id)
    )

    total_completed = (
        LessonCompletion.objects
        .filter(
            student=student,
            is_completed=True
        )
        .count()
    )

    total_lessons = (
        LessonCompletion.objects
        .filter(
            student=student
        )
        .count()
    )

    pending_lessons = (
        total_lessons -
        total_completed
    )

    completion_rate = 0

    if total_lessons > 0:
        completion_rate = round(
            (
                total_completed /
                total_lessons
            ) * 100,
            2
        )

    StudentDashboard.objects.update_or_create(
        student=student,
        defaults={
            "completed_lessons":
                total_completed,

            "pending_lessons":
                pending_lessons,

            "completion_rate":
                completion_rate,
        }
    )

    return (
        f"Dashboard refreshed "
        f"for student {student_id}"
    )


# ==========================================================
# Lesson Completion Processing
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def process_lesson_completion(
    self,
    completion_id
):
    """
    Called whenever a lesson
    is marked complete.

    Future location for:

    - achievements
    - badges
    - streaks
    - module unlocks
    """

    from content_management.models import (
        LessonCompletion
    )

    # Query completion record and prefetch related student and module models (module FK)
    completion = (
        LessonCompletion.objects
        .select_related(
            "student",
            "module"
        )
        .get(
            pk=completion_id
        )
    )

    # Trigger asynchronous update of StudentDashboard summary table
    refresh_student_dashboard_task.delay(
        completion.student_id
    )

    return (
        f"Processed completion "
        f"{completion_id}"
    )


# ==========================================================
# Module Completion Statistics
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def generate_module_completion_stats(
    self,
    module_id
):
    """
    Generates module analytics.

    Useful for:

    - teacher dashboard
    - admin dashboard
    - reporting
    """

    from content_management.models import (
        Module,
        LessonCompletion
    )

    module = (
        Module.objects
        .get(pk=module_id)
    )

    completion_count = (
        LessonCompletion.objects
        .filter(
            lesson__module=module,
            is_completed=True
        )
        .values(
            "student"
        )
        .distinct()
        .count()
    )

    return {
        "module_id":
            module.id,

        "module_title":
            module.title,

        "completed_students":
            completion_count,
    }


# ==========================================================
# Teacher Progress Analytics
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def generate_teacher_module_analytics(
    self,
    teacher_id
):
    """
    Analytics visible to teachers.

    Example:

    Teacher Dashboard

    - total modules
    - total chapters
    - completion stats
    """

    from users.models import User

    teacher = (
        User.objects
        .get(pk=teacher_id)
    )

    chapters = (
        CacheService
        .get_teacher_chapters(
            teacher
        )
        .count()
    )

    modules = (
        CacheService
        .get_teacher_modules(
            teacher
        )
        .count()
    )

    return {
        "teacher_id":
            teacher.id,

        "chapters":
            chapters,

        "modules":
            modules,
    }


# ==========================================================
# Nightly Dashboard Aggregation
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def aggregate_content_analytics(
    self
):
    """
    Nightly scheduled task.

    Example:

    2 AM every night.

    Stores expensive metrics
    for dashboards.
    """

    from content_management.models import (
        Chapter,
        Module,
        LessonCompletion
    )

    analytics = {
        "chapters":
            Chapter.objects.count(),

        "modules":
            Module.objects.count(),

        "published_modules":
            Module.objects.filter(
                is_published=True
            ).count(),

        "lesson_completions":
            LessonCompletion.objects.filter(
                is_completed=True
            ).count()
    }

    return analytics