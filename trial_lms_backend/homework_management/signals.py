"""
homework_management/signals.py

Signals should be lightweight.

Responsibilities:

HomeworkSubmission
        ↓
Queue Celery Tasks

Never execute expensive logic
inside signals.
"""

from django.db import transaction

from django.db.models.signals import (
    post_save
)

from django.dispatch import receiver

from homework_management.models import (
    HomeworkSubmission
)

from homework_management.tasks import (
    process_homework_submission,
    process_homework_grading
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
    Triggered whenever a homework
    submission is created or updated.
    """

    if created:

        transaction.on_commit(
            lambda:
            process_homework_submission.delay(
                instance.id
            )
        )

        return

    if instance.status == "GRADED":

        transaction.on_commit(
            lambda:
            process_homework_grading.delay(
                instance.id
            )
        )