from django.db.models.signals import post_save
from django.dispatch import receiver

from homework_management.models import (
    HomeworkSubmission
)

from homework_management.services.report_service import (
    refresh_homework_report
)

from analytics_performance.services.dashboard_service import (
    refresh_student_dashboard
)


@receiver(
    post_save,
    sender=HomeworkSubmission
)
def homework_submission_saved(
    sender,
    instance,
    created,
    **kwargs
):
    """
    Refresh homework reports and student dashboard
    whenever homework is submitted or graded.
    """

    refresh_homework_report(
        instance.homework
    )

    refresh_student_dashboard(
        instance.student
    )