# analytics_performance/services/performance_service.py

from content_management.models import (
    ModuleProgress,
    LessonCompletion
)

from analytics_performance.models import (
    PerformanceHistory
)


def create_performance_history(
    report
):

    student = report.student

    modules_completed = (
        ModuleProgress.objects
        .filter(
            student=student,
            is_completed=True
        )
        .count()
    )

    lessons_completed = (
        LessonCompletion.objects
        .filter(
            student=student,
            is_completed=True
        )
        .count()
    )

    completion_rate = 0

    total_modules = (
        ModuleProgress.objects
        .filter(
            student=student
        )
        .count()
    )

    if total_modules > 0:

        completion_rate = (
            modules_completed
            /
            total_modules
        ) * 100

    return (
        PerformanceHistory.objects
        .create(
            student=student,

            school=report.school,

            subject=report.subject,

            module=report.module,

            assessment=report.assessment,

            report=report,

            result=report.result,

            modules_completed=
                modules_completed,

            lessons_completed=
                lessons_completed,

            completion_rate=
                round(
                    completion_rate,
                    2
                )
        )
    )