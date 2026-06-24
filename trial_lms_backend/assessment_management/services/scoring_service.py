def calculate_score(
    batch,
    answers
):
    """
    Calculate score for a student's submission.

    Args:
        batch: MCQBatch instance
        answers: {
            "<question_uuid>": "A",
            "<question_uuid>": "C"
        }

    Returns:
        int: Total correct answers
    """

    score = 0

    questions = (
        batch.questions.all()
    )

    for question in questions:

        selected_option = (
            answers.get(
                str(question.id)
            )
        )

        if (
            selected_option and
            selected_option.upper() ==
            question.correct_option.upper()
        ):
            score += 1

    return score