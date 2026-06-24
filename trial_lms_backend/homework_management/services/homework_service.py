from django.utils import timezone

from homework_management.models import (
    HomeworkSubmission
)


def submit_homework(
    homework,
    student,
    answers,
    attachment=None
):

    submission, created = (
        HomeworkSubmission.objects.update_or_create(
            homework=homework,
            student=student,
            defaults={
                "answers": answers,
                "attachment": attachment,
                "status": "SUBMITTED",
                "submitted_at": timezone.now()
            }
        )
    )

    return submission