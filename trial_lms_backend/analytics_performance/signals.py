"""
analytics_performance/signals.py

Signals should only enqueue tasks.

Heavy analytics logic belongs
inside Celery workers.
"""

from django.db import transaction

from django.db.models.signals import (
    post_save
)

from django.dispatch import receiver

from assessment_management.models import (
    AssessmentSubmission
)

from content_management.models import (
    ModuleProgress,
    LessonCompletion
)

from analytics_performance.models import (
    ResultReport
)

from analytics_performance.tasks import (
    generate_result_report,
    generate_performance_history,
    refresh_student_dashboard_task,
    refresh_class_dashboard_task
)

#================================
# Assessment Submission Signal
#================================

@receiver(
    post_save,
    sender=AssessmentSubmission
)
def assessment_submitted(
    sender,
    instance,
    created,
    **kwargs
):
    """
    Assessment submitted.

    Queue analytics pipeline.
    """

    if not created:
        return

    transaction.on_commit(
        lambda:
        generate_result_report.delay(
            instance.id
        )
    )

#================================
# Module Progress Signal
#================================


@receiver(
    post_save,
    sender=ModuleProgress
)
def module_completed(
    sender,
    instance,
    **kwargs
):
    """
    Refresh dashboard when
    module completed.
    """

    if not instance.is_completed:
        return

    transaction.on_commit(
        lambda:
        refresh_student_dashboard_task.delay(
            instance.student.id
        )
    )

#================================
# Lesson Completion Signal
#================================

@receiver(
    post_save,
    sender=LessonCompletion
)
def lesson_completed(
    sender,
    instance,
    **kwargs
):
    """
    Refresh dashboard when
    lesson completed.
    """

    if not instance.is_completed:
        return

    transaction.on_commit(
        lambda:
        refresh_student_dashboard_task.delay(
            instance.student.id
        )
    )

