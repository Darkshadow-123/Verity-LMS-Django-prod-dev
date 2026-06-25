"""
homework_management/tasks.py

Homework background processing.

Submission
      ↓
Report Refresh
      ↓
Dashboard Refresh

Future:

- AI Grading
- Notifications
- Reminders
"""



from celery import shared_task

# ==========================================================
# Refresh HomeWork Report
# ==========================================================


@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 5},
)
def refresh_homework_report_task(
    self,
    homework_id
):
    """
    Recalculate report metrics.
    """

    from homework_management.models import (
        HomeworkRepository
    )

    from homework_management.services.report_service import (
        refresh_homework_report
    )

    homework = (
        HomeworkRepository.objects
        .get(
            pk=homework_id
        )
    )

    refresh_homework_report(
        homework
    )

# ==========================================================
# Dashboard Refresh
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def refresh_homework_dashboard_task(
    self,
    student_id
):
    """
    Homework contributes
    to dashboard updates.
    """

    from users.models import User

    from analytics_performance.tasks import (
        refresh_student_dashboard_task
    )

    refresh_student_dashboard_task.delay(
        student_id
    )

# ==========================================================
# Submission Pipeline
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def process_homework_submission(
    self,
    submission_id
):
    """
    HomeworkSubmission
            ↓
    Report Refresh
            ↓
    Dashboard Refresh
    """

    from homework_management.models import (
        HomeworkSubmission
    )

    submission = (
        HomeworkSubmission.objects
        .select_related(
            "student",
            "homework"
        )
        .get(
            pk=submission_id
        )
    )

    refresh_homework_report_task.delay(
        submission.homework.id
    )

    refresh_homework_dashboard_task.delay(
        submission.student.id
    )

# ==========================================================
# Homework Grading Pipeline
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def process_homework_grading(
    self,
    submission_id
):
    """
    Trigger after grading.
    """

    from homework_management.models import (
        HomeworkSubmission
    )

    submission = (
        HomeworkSubmission.objects
        .select_related(
            "student",
            "homework"
        )
        .get(
            pk=submission_id
        )
    )

    refresh_homework_report_task.delay(
        submission.homework.id
    )

    refresh_homework_dashboard_task.delay(
        submission.student.id
    )