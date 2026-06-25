import logging

from django.db import transaction

from django.db.models.signals import (
    post_save,
    post_delete
)

from django.dispatch import receiver

from .models import (
    Chapter,
    Module,
    LessonContent
)

from content_management.tasks import (
    refresh_teacher_content_cache_task
)

logger = logging.getLogger(__name__)


# ==========================================================
# Helper Function
# ==========================================================

def get_teacher_ids_from_subject(
    subject
):
    """
    Return unique teacher IDs assigned
    to a subject.
    """

    return list(
        subject.teacher_assignments
        .values_list(
            "teacher_id",
            flat=True
        )
        .distinct()
    )


def invalidate_teacher_cache(
    teacher_ids
):
    """
    Refresh teacher cache after
    successful database commit.

    Prevents workers from reading
    uncommitted data.
    """

    teacher_ids = list(
        set(teacher_ids)
    )

    def enqueue():

        for teacher_id in teacher_ids:

            refresh_teacher_content_cache_task.delay(
                teacher_id
            )

    transaction.on_commit(
        enqueue
    )

# ==========================================================
# Module Signals
# ==========================================================

@receiver(post_save, sender=Module)
@receiver(post_delete, sender=Module)
def module_cache_handler(
    sender,
    instance,
    **kwargs
):
    """
    Triggered when module changes.

    Affects:

    - Teacher chapter list
    - Teacher module list
    """

    teacher_ids = (
        get_teacher_ids_from_subject(
            instance.chapter.subject
        )
    )

    invalidate_teacher_cache(
        teacher_ids
    )


# ==========================================================
# Chapter Signals
# ==========================================================

@receiver(post_save, sender=Chapter)
@receiver(post_delete, sender=Chapter)
def chapter_cache_handler(
    sender,
    instance,
    **kwargs
):
    """
    Triggered when chapter changes.
    """

    teacher_ids = (
        get_teacher_ids_from_subject(
            instance.subject
        )
    )

    invalidate_teacher_cache(
        teacher_ids
    )


# ==========================================================
# Lesson Content Signals
# ==========================================================

@receiver(post_save, sender=LessonContent)
@receiver(post_delete, sender=LessonContent)
def lesson_content_cache_handler(
    sender,
    instance,
    **kwargs
):
    """
    Triggered when lesson content
    changes.
    """

    teacher_ids = (
        get_teacher_ids_from_subject(
            instance.module.chapter.subject
        )
    )

    invalidate_teacher_cache(
        teacher_ids
    )