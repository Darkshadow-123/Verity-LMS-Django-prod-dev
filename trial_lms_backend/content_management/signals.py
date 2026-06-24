from django.db.models.signals import (
    post_save,
    post_delete
)

from django.dispatch import receiver

from .models import (
    Module,
    Chapter,
    LessonContent
)

from .services.cache_service import (
    CacheService
)

print("<!---- Initializing content_management Signals... ----!>")
##Module Cache Invalidation

@receiver(post_save, sender=Module)
@receiver(post_delete, sender=Module)
def clear_module_cache(
    sender,
    instance,
    **kwargs
):

    teacher_ids = (
        instance.chapter.subject
        .teacher_assignments
        .values_list(
            "teacher_id",
            flat=True
        )
    )

    for teacher_id in teacher_ids:

        CacheService.clear_teacher_cache(
            teacher_id
        )

##Chapter Cache invalidation

@receiver(post_save, sender=Chapter)
@receiver(post_delete, sender=Chapter)
def clear_chapter_cache(
    sender,
    instance,
    **kwargs
):

    teacher_ids = (
        instance.subject.teacher_assignments
        .values_list(
            "teacher_id",
            flat=True
        )
    )

    for teacher_id in teacher_ids:

        CacheService.clear_teacher_cache(
            teacher_id
        )

##Lesson Cache Invalidation
@receiver(post_save, sender=LessonContent)
@receiver(post_delete, sender=LessonContent)
def clear_lesson_cache(
    sender,
    instance,
    **kwargs
):

    teacher_ids = (
        instance.module.chapter.subject
        .teacher_assignments
        .values_list(
            "teacher_id",
            flat=True
        )
    )

    for teacher_id in teacher_ids:

        CacheService.clear_teacher_cache(
            teacher_id
        )

print("<!---- Initialized content_management Signals... ----!>")