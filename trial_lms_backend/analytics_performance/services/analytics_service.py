# analytics_performance/services/analytics_service.py

from django.db.models import (
    Avg,
    Max,
    Min,
    Count
)

from analytics_performance.models import (
    ResultReport,
)

from content_management.models import (
    ModuleProgress,
    LessonCompletion
)


def generate_student_analytics(student):

    reports = (
        ResultReport.objects
        .filter(student=student)
    )

    total_tests = reports.count()

    average_score = (
        reports.aggregate(
            avg=Avg("percentage")
        )["avg"] or 0
    )

    highest_score = (
        reports.aggregate(
            highest=Max("percentage")
        )["highest"] or 0
    )

    lowest_score = (
        reports.aggregate(
            lowest=Min("percentage")
        )["lowest"] or 0
    )

    strengths = []
    weaknesses = []

    if average_score >= 80:
        strengths.append(
            "Excellent academic performance"
        )

    if average_score < 50:
        weaknesses.append(
            "Needs improvement in assessments"
        )

    return {
        "student_id": str(student.id),

        "total_tests": total_tests,

        "average_score": round(
            average_score,
            2
        ),

        "highest_score": highest_score,

        "lowest_score": lowest_score,

        "strengths": strengths,

        "weaknesses": weaknesses,
    }


def generate_class_analytics(
    grade,
    subject
):

    reports = (
        ResultReport.objects
        .filter(
            grade=grade,
            subject=subject
        )
        .select_related(
            "student"
        )
    )

    total_students = (
        reports.values(
            "student"
        )
        .distinct()
        .count()
    )

    total_assessments = (
        reports.count()
    )

    average_score = (
        reports.aggregate(
            avg=Avg(
                "percentage"
            )
        )["avg"] or 0
    )

    highest_score = (
        reports.aggregate(
            high=Max(
                "percentage"
            )
        )["high"] or 0
    )

    lowest_score = (
        reports.aggregate(
            low=Min(
                "percentage"
            )
        )["low"] or 0
    )

    pass_count = (
        reports.filter(
            passed=True
        ).count()
    )

    pass_rate = 0

    if total_assessments:

        pass_rate = (
            pass_count
            /
            total_assessments
        ) * 100

    module_completion_rate = (
        ModuleProgress.objects
        .filter(
            module__chapter__subject=subject,
            is_completed=True
        )
        .count()
    )

    lesson_completion_rate = (
        LessonCompletion.objects
        .filter(
            module__chapter__subject=subject,
            is_completed=True
        )
        .count()
    )

    top_students = (
        reports
        .values(
            "student__id",
            "student__first_name",
            "student__last_name"
        )
        .annotate(
            average=Avg(
                "percentage"
            )
        )
        .order_by(
            "-average"
        )[:5]
    )

    weak_students = (
        reports
        .values(
            "student__id",
            "student__first_name",
            "student__last_name"
        )
        .annotate(
            average=Avg(
                "percentage"
            )
        )
        .order_by(
            "average"
        )[:5]
    )

    return {

        "grade":
            grade.name,

        "subject":
            subject.subject_name,

        "total_students":
            total_students,

        "total_assessments":
            total_assessments,

        "class_average":
            round(
                average_score,
                2
            ),

        "highest_score":
            round(
                highest_score,
                2
            ),

        "lowest_score":
            round(
                lowest_score,
                2
            ),

        "pass_rate":
            round(
                pass_rate,
                2
            ),

        "module_completions":
            module_completion_rate,

        "lesson_completions":
            lesson_completion_rate,

        "top_students":
            list(
                top_students
            ),

        "weak_students":
            list(
                weak_students
            ),

        "performance_level":
            (
                "Excellent"
                if average_score >= 80
                else
                "Good"
                if average_score >= 60
                else
                "Needs Improvement"
            )
    }