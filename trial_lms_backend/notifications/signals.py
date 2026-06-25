from django.db import transaction

from django.db.models.signals import (
    post_save
)

from django.dispatch import receiver

from homework_management.models import (
    HomeworkSubmission
)

from assessment_management.models import (
    Assessment
)

from content_management.models import (
    Module
)

from notifications.tasks import (
    notify_homework_graded,
    notify_assessment_open,
    notify_new_content
)

###Homework Graded

@receiver(
    post_save,
    sender=HomeworkSubmission
)
def homework_graded(
    sender,
    instance,
    **kwargs
):

    if (
        instance.status
        !=
        "GRADED"
    ):
        return

    transaction.on_commit(
        lambda:
        notify_homework_graded.delay(
            instance.id
        )
    )

### Assessment Created

@receiver(
    post_save,
    sender=Assessment
)
def assessment_created(
    sender,
    instance,
    created,
    **kwargs
):

    if not created:
        return

    transaction.on_commit(
        lambda:
        notify_assessment_open.delay(
            instance.id
        )
    )

### Module Published

@receiver(
    post_save,
    sender=Module
)
def module_published(
    sender,
    instance,
    created,
    **kwargs
):

    if not instance.is_published:
        return

    transaction.on_commit(
        lambda:
        notify_new_content.delay(
            instance.id
        )
    )