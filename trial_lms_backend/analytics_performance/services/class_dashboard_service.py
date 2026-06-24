# analytics_performance/services/class_dashboard_service.py

from django.db.models import Avg

from analytics_performance.models import (
    ClassDashboard,
    ResultReport
)


def refresh_class_dashboard(
    grade,
    subject
):

    reports = (
        ResultReport.objects
        .filter(
            grade=grade,
            subject=subject
        )
    )

    average = (
        reports.aggregate(
            avg=Avg(
                "percentage"
            )
        )["avg"] or 0
    )

    dashboard, _ = (
        ClassDashboard.objects
        .get_or_create(
            school=grade.school,
            grade=grade,
            subject=subject
        )
    )

    dashboard.class_average = (
        average
    )

    dashboard.total_students = (
        reports.values(
            "student"
        )
        .distinct()
        .count()
    )

    dashboard.total_assessments = (
        reports.count()
    )

    dashboard.save()

    return dashboard