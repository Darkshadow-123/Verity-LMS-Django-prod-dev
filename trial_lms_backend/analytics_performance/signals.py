from django.db.models.signals import (
    post_save
)

from django.dispatch import receiver

from assessment_management.models import (
    AssessmentSubmission
)

from content_management.models import (
    ModuleProgress,
    LessonCompletion
)

from analytics_performance.models import (
    ResultReport
)

from analytics_performance.services.dashboard_service import (
    refresh_student_dashboard
)

from analytics_performance.services.class_dashboard_service import (
    refresh_class_dashboard
)

from analytics_performance.services.performance_service import (
    create_performance_history
)

@receiver(
    post_save,
    sender=AssessmentSubmission
)
def assessment_submitted(
    sender,
    instance,
    created,
    **kwargs
):

    if not created:
        return

    refresh_student_dashboard(
        instance.student
    )

@receiver(
    post_save,
    sender=ResultReport
)
def report_created(
    sender,
    instance,
    created,
    **kwargs
):

    if not created:
        return

    create_performance_history(
        instance
    )

    refresh_class_dashboard(
        instance.grade,
        instance.subject
    )


## Refresh after module completion
@receiver(
    post_save,
    sender=ModuleProgress
)
def module_completed(
    sender,
    instance,
    created,
    **kwargs
):

    if not instance.is_completed:
        return

    refresh_student_dashboard(
        instance.student
    )

##Refresh After Lesson Completion

@receiver(
    post_save,
    sender=LessonCompletion
)
def lesson_completed(
    sender,
    instance,
    **kwargs
):

    if not instance.is_completed:
        return

    refresh_student_dashboard(
        instance.student
    )