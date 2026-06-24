import random

from django.db import transaction

from assessment_management.models import (
    MCQPool,
    MCQBatch
)


@transaction.atomic
def generate_batches_for_class(
    assessment,
    students
):
    """
    Generate unique MCQ batches for students.

    - Prevents infinite loops
    - Supports UUID keys
    - Uses DB transaction
    - Reuses existing batch if already created
    """

    pool = list(
        MCQPool.objects.filter(
            module=assessment.module
        )
    )

    total_questions = (
        assessment.total_questions
    )

    if len(pool) < total_questions:
        raise ValueError(
            f"Question pool contains "
            f"{len(pool)} questions but "
            f"{total_questions} required."
        )

    used_combinations = set()

    batches = []

    max_attempts = 100

    for student in students:

        existing_batch = (
            MCQBatch.objects.filter(
                assessment=assessment,
                student=student
            )
            .first()
        )

        if existing_batch:
            batches.append(
                existing_batch
            )
            continue

        batch_created = False

        for _ in range(max_attempts):

            selected = random.sample(
                pool,
                total_questions
            )

            combination_key = tuple(
                sorted(
                    str(q.id)
                    for q in selected
                )
            )

            if (
                combination_key
                in used_combinations
            ):
                continue

            used_combinations.add(
                combination_key
            )

            batch = (
                MCQBatch.objects.create(
                    assessment=assessment,
                    student=student
                )
            )

            batch.questions.set(
                selected
            )

            batches.append(batch)

            batch_created = True

            break

        if not batch_created:

            raise ValueError(
                "Unable to generate unique "
                "question combinations. "
                "Increase question pool size."
            )

    return batches