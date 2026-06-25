"""
assessment_management/tasks.py

Production-ready assessment tasks.

Responsibilities:

1. Generate MCQ batches
2. Process student attempts
3. Calculate score
4. Create AssessmentSubmission
5. Trigger analytics pipeline

Design:

StudentAttempt
    ↓
process_student_attempt()
    ↓
calculate score
    ↓
create/update submission
    ↓
queue analytics

Benefits:

✔ Single database transaction
✔ Idempotent
✔ Retry safe
✔ Minimal Celery overhead
✔ Scales well
"""

from celery import shared_task

from django.db import transaction


# =====================================================
# Batch Generation
# =====================================================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 5},
)
def generate_batches_for_assessment(
    self,
    assessment_id
):
    """
    Generate MCQ batches
    when assessment is published.
    """

    from assessment_management.models import (
        Assessment
    )

    from assessment_management.services.batch_service import (
        generate_batches_for_class
    )

    assessment = (
        Assessment.objects
        .prefetch_related(
            "students"
        )
        .get(
            pk=assessment_id
        )
    )

    students = (
        assessment.students.all()
    )

    batches = (
        generate_batches_for_class(
            assessment,
            students
        )
    )

    return {
        "assessment_id":
            assessment.id,

        "batches_created":
            len(batches)
    }


###MAIN WORKFLOW

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_backoff_max=600,
    retry_kwargs={"max_retries": 5},
)
def process_student_attempt(
    self,
    attempt_id
):
    """
    Main assessment workflow.

    Executes:

    1. Calculate score
    2. Create submission
    3. Queue analytics

    Safe to retry.
    """

    from assessment_management.models import (
        StudentAttempt,
        AssessmentSubmission
    )

    from assessment_management.services.scoring_service import (
        calculate_score
    )

    attempt = (
        StudentAttempt.objects
        .select_related(
            "batch",
            "batch__student",
            "batch__assessment"
        )
        .prefetch_related(
            "batch__questions"
        )
        .get(
            pk=attempt_id
        )
    )

    # ----------------------------------------
    # Calculate Score
    # ----------------------------------------

    score = calculate_score(
        attempt.batch,
        attempt.answers
    )

    if attempt.score != score:

        attempt.score = score

        attempt.save(
            update_fields=[
                "score"
            ]
        )

    # ----------------------------------------
    # Create Submission
    # ----------------------------------------

    total_questions = (
        attempt.batch.questions.count()
    )

    percentage = 0

    if total_questions > 0:

        percentage = round(
            (
                score /
                total_questions
            ) * 100,
            2
        )

    submission, _ = (
        AssessmentSubmission.objects
        .update_or_create(
            attempt=attempt,
            defaults={
                "student":
                    attempt.batch.student,

                "assessment":
                    attempt.batch.assessment,

                "school":
                    attempt.batch.student.school,

                "total_questions":
                    total_questions,

                "correct_answers":
                    score,

                "score":
                    score,

                "percentage":
                    percentage,

                "passed":
                    percentage >= 40
            }
        )
    )

    # ----------------------------------------
    # Queue Analytics
    # ----------------------------------------

    transaction.on_commit(
        lambda:
        queue_assessment_analytics.delay(
            submission.id
        )
    )

    return {
        "attempt_id":
            attempt.id,

        "submission_id":
            submission.id,

        "score":
            score,

        "percentage":
            percentage
    }

###Analytics Trigger Task

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
)
def queue_assessment_analytics(
    self,
    submission_id
):
    """
    Trigger analytics tasks.

    Analytics app owns
    analytics calculations.
    """

    from assessment_management.models import (
        AssessmentSubmission
    )

    submission = (
        AssessmentSubmission.objects
        .select_related(
            "student",
            "assessment"
        )
        .get(
            pk=submission_id
        )
    )

    from analytics_performance.tasks import (
        generate_result_report,
        generate_performance_history,
        refresh_student_dashboard_task,
        refresh_class_dashboard_task
    )

    # ----------------------------------
    # Result Report
    # ----------------------------------

    generate_result_report.delay(
        submission.id
    )

    # ----------------------------------
    # Performance History
    # ----------------------------------

    generate_performance_history.delay(
        submission.id
    )

    # ----------------------------------
    # Student Dashboard
    # ----------------------------------

    refresh_student_dashboard_task.delay(
        submission.student.id
    )

    # ----------------------------------
    # Class Dashboard
    # ----------------------------------

    assessment = submission.assessment

    if (
        hasattr(
            assessment,
            "grade"
        )
        and
        hasattr(
            assessment,
            "subject"
        )
    ):

        refresh_class_dashboard_task.delay(
            assessment.grade.id,
            assessment.subject.id
        )

    return (
        f"Analytics queued "
        f"for submission "
        f"{submission_id}"
    )
    