from decimal import Decimal

from assessment_management.models import (
    AssessmentSubmission
)

from analytics_performance.services.result_report_service import (
    create_result_report
)


PASS_PERCENTAGE = 40


# assessment_management/services/submission_service.py

def create_assessment_submission(
    attempt
):

    from analytics_performance.services.analytics_service import (
        create_result_report
    )

    total_questions = (
        attempt.batch.questions.count()
    )

    percentage = (
        attempt.score /
        total_questions
    ) * 100

    submission = (
        AssessmentSubmission.objects.create(
            student=attempt.batch.student,
            assessment=attempt.batch.assessment,
            attempt=attempt,
            school=attempt.batch.student.school,
            total_questions=total_questions,
            correct_answers=attempt.score,
            score=attempt.score,
            percentage=percentage,
            passed=percentage >= PASS_PERCENTAGE
        )
    )

    create_result_report(
        submission
    )

    return submission