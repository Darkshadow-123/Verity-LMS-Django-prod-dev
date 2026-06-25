from django.db import transaction

from django.db.models.signals import (
    post_save
)

from django.dispatch import receiver

from assessment_management.tasks import (
    process_student_attempt
)

from assessment_management.models import (
    StudentAttempt
)


@receiver(
    post_save,
    sender=StudentAttempt
)
def student_attempt_created(
    sender,
    instance,
    created,
    **kwargs
):

    if not created:
        return

    transaction.on_commit(
        lambda:
        process_student_attempt.delay(
            instance.id
        )
    )