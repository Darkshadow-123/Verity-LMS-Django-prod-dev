from analytics_performance.models import (
    ResultReport
)

from content_management.models import (
    Module
)


def create_result_report(
    submission
):
    """
    Create analytics record
    from assessment submission.
    """

    assessment = submission.assessment

    module = assessment.module

    chapter = module.chapter

    subject = chapter.subject

    grade = chapter.grade

    return ResultReport.objects.create(
        student=submission.student,
        school=submission.school,
        grade=grade,
        subject=subject,
        chapter=chapter,
        module=module,
        assessment=assessment,
        result=submission.score,
        score=submission.score,
        total_marks=submission.total_questions,
        percentage=submission.percentage,
        passed=submission.passed
    )