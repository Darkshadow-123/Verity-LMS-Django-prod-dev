from django.utils import timezone

from datetime import timedelta

from homework_management.models import (
    HomeworkSubmission
)

from notifications.tasks import (
    send_homework_reminder
)


class ReminderService:
    """
    Scheduled reminder service.

    Called by Celery Beat.
    """

    @staticmethod
    def queue_homework_reminders():
        """
        Queue reminders for homework
        due within 24 hours.
        """

        now = timezone.now()

        upcoming_deadline = (
            now +
            timedelta(hours=24)
        )

        submissions = (
            HomeworkSubmission.objects
            .select_related(
                "student",
                "homework"
            )
            .filter(
                status="SUBMITTED",
                homework__due_date__lte=
                    upcoming_deadline,
                homework__due_date__gte=
                    now
            )
        )

        queued = 0

        for submission in submissions:

            send_homework_reminder.delay(
                str(submission.id)
            )

            queued += 1

        return queued