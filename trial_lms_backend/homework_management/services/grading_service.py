from django.utils import timezone

from homework_management.models import (
    HomeworkSubmission
)


def grade_homework(
    submission,
    marks,
    feedback=""
):

    submission.marks = marks

    submission.feedback = feedback

    submission.status = "GRADED"

    submission.graded_at = timezone.now()

    submission.save(
        update_fields=[
            "marks",
            "feedback",
            "status",
            "graded_at"
        ]
    )

    return submission