"""
analytics_performance/tasks.py

Background analytics processing.

Responsibilities

AssessmentSubmission
        ↓
ResultReport
        ↓
PerformanceHistory
        ↓
Dashboards
        ↓
Analytics Snapshots

All tasks are:

✔ Idempotent
✔ Retry Safe
✔ Queue Friendly
✔ Production Ready
"""

from celery import shared_task


# ==========================================================
# Result Report Generation
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_backoff_max=600,
    retry_kwargs={"max_retries": 5},
)
def generate_result_report(
    self,
    submission_id
):
    """
    Create ResultReport
    from AssessmentSubmission.
    """

    from assessment_management.models import (
        AssessmentSubmission
    )

    from models import (
        ResultReport
    )

    from services.result_report_service import (
        create_result_report
    )

    submission = (
        AssessmentSubmission.objects
        .select_related(
            "student",
            "assessment"
        )
        .get(
            pk=submission_id
        )
    )

    existing = (
        ResultReport.objects
        .filter(
            assessment=submission.assessment,
            student=submission.student
        )
        .first()
    )

    if existing:
        report = existing

    else:
        report = (
            create_result_report(
                submission
            )
        )

    generate_performance_history.delay(
        report.id
    )

    refresh_student_dashboard_task.delay(
        report.student.id
    )

    refresh_class_dashboard_task.delay(
        report.grade.id,
        report.subject.id
    )

    return report.id

# ==========================================================
# Performance History
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 5},
)
def generate_performance_history(
    self,
    report_id
):
    """
    Generate historical
    performance snapshot.
    """

    from analytics_performance.models import (
        ResultReport,
        PerformanceHistory
    )

    from analytics_performance.services.performance_service import (
        create_performance_history
    )

    report = (
        ResultReport.objects
        .select_related(
            "student"
        )
        .get(
            pk=report_id
        )
    )

    exists = (
        PerformanceHistory.objects
        .filter(
            report=report
        )
        .exists()
    )

    if exists:
        return

    create_performance_history(
        report
    )

# ==========================================================
# Student Dashboard
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 5},
)
def refresh_student_dashboard_task(
    self,
    student_id
):
    """
    Recompute dashboard.

    Triggered by:

    - Assessment
    - Homework
    - Content completion
    """

    from users.models import User

    from analytics_performance.services.dashboard_service import (
        refresh_student_dashboard
    )

    student = (
        User.objects.get(
            pk=student_id
        )
    )

    refresh_student_dashboard(
        student
    )

# ==========================================================
# Class Dashboard
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 5},
)
def refresh_class_dashboard_task(
    self,
    grade_id,
    subject_id
):
    """
    Refresh aggregate class metrics.
    """

    from academics.models import (
        Grade,
        Subject
    )

    from services.class_dashboard_service import (
        refresh_class_dashboard
    )

    grade = (
        Grade.objects.get(
            pk=grade_id
        )
    )

    subject = (
        Subject.objects.get(
            pk=subject_id
        )
    )

    refresh_class_dashboard(
        grade,
        subject
    )

# ==========================================================
# Student Analytics
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def generate_student_analytics_task(
    self,
    student_id
):
    """
    Heavy analytics generation.
    """

    from users.models import User

    from analytics_performance.services.analytics_service import (
        generate_student_analytics
    )

    student = (
        User.objects.get(
            pk=student_id
        )
    )

    return (
        generate_student_analytics(
            student
        )
    )



# ==========================================================
# Class Analytics
# ==========================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def generate_class_analytics_task(
    self,
    grade_id,
    subject_id
):
    """
    Heavy aggregate reporting.
    """

    from academics.models import (
        Grade,
        Subject
    )

    from analytics_performance.services.analytics_service import (
        generate_class_analytics
    )

    grade = (
        Grade.objects.get(
            pk=grade_id
        )
    )

    subject = (
        Subject.objects.get(
            pk=subject_id
        )
    )

    return (
        generate_class_analytics(
            grade,
            subject
        )
    )