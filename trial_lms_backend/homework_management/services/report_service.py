from homework_management.models import (
    HomeworkSubmission,
    HomeworkReport
)


def refresh_homework_report(
    homework
):
    """
    Recalculate homework report statistics.
    Called automatically after
    submission and grading.
    """

    submissions = (
        HomeworkSubmission.objects
        .filter(
            homework=homework
        )
    )

    total = submissions.count()

    submitted = (
        submissions.filter(
            status__in=[
                "SUBMITTED",
                "GRADED"
            ]
        )
        .count()
    )

    report, _ = (
        HomeworkReport.objects
        .get_or_create(
            homework=homework
        )
    )

    report.submitted_count = submitted

    report.pending_count = (
        total - submitted
    )

    report.save(
        update_fields=[
            "submitted_count",
            "pending_count",
            "generated_at"
        ]
    )

    return report