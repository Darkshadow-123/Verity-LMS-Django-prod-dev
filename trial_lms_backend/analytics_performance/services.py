from django.db.models import Avg

from .models import (
    ResultReport,
    PerformanceHistory,
    StudentAnalytics,
    ClassAnalytics
)

### General Analytics Engine

##CREATE RESULT REPORT & Performance History

def create_result_report(student, assessment, result, meta):

    return ResultReport.objects.create(
        student=student,
        grade=meta["grade"],
        subject=meta["subject"],
        chapter=meta["chapter"],
        module=meta["module"],
        assessment=assessment,
        result=result
    )

def create_performance_history(report):

    return PerformanceHistory.objects.create(
        student=report.student,
        subject=report.subject,
        module=report.module,
        assessment=report.assessment,
        report=report,
        result=report.result
    )
## student analytics engine
def generate_student_analytics(student):

    reports = ResultReport.objects.filter(student=student)

    avg_score = reports.aggregate(avg=Avg("result"))["avg"] or 0

    return {
        "student_id": student.id,
        "average_score": avg_score,
        "total_tests": reports.count(),
        "strength": "High" if avg_score > 75 else "Medium",
        "weakness": "Low" if avg_score < 50 else "Moderate"
    }


## Class Analytics Engine

def generate_class_analytics(grade, subject):

    reports = ResultReport.objects.filter(
        grade=grade,
        subject=subject
    )

    avg_score = reports.aggregate(avg=Avg("result"))["avg"] or 0

    return {
        "grade": grade.name,
        "subject": subject.subject_name,
        "class_average": avg_score,
        "performance_level": (
            "Excellent" if avg_score > 80 else
            "Good" if avg_score > 60 else
            "Needs Improvement"
        )
    }

## For Pre-Computed Dashboard:

from django.db.models import Avg

from .models import (
    StudentDashboard,
    StudentSubjectDashboard,
    ClassDashboard
)

from .models import ResultReport

## Student Dashboard
def refresh_student_dashboard(student):

    reports = ResultReport.objects.filter(
        student=student
    )

    average = (
        reports.aggregate(avg=Avg("result"))
        .get("avg") or 0
    )

    dashboard, _ = (
        StudentDashboard.objects.get_or_create(
            student=student,
            grade=student.student_profile.grade
        )
    )

    dashboard.overall_average = average
    dashboard.total_assessments = reports.count()

    dashboard.save()

    return dashboard

## Class Dashboard

def refresh_class_dashboard(
    grade,
    subject
):

    reports = ResultReport.objects.filter(
        grade=grade,
        subject=subject
    )

    average = (
        reports.aggregate(avg=Avg("result"))
        .get("avg") or 0
    )

    dashboard, _ = (
        ClassDashboard.objects.get_or_create(
            grade=grade,
            subject=subject
        )
    )

    dashboard.class_average = average
    dashboard.total_assessments = reports.count()

    dashboard.save()

    return dashboard

### basic Flow should be

##refresh_student_dashboard(student)
##refresh_class_dashboard(
##    grade,
##    subject
##)

def get_student_dashboard(student):

    dashboard = (
        StudentDashboard.objects
        .select_related("grade")
        .get(
            student=student
        )
    )

    return {
        "overall_average":
            dashboard.overall_average,

        "total_assessments":
            dashboard.total_assessments,

        "total_modules_completed":
            dashboard.total_modules_completed,

        "total_lessons_completed":
            dashboard.total_lessons_completed,

        "strengths":
            dashboard.strengths,

        "weaknesses":
            dashboard.weaknesses,

        "last_updated":
            dashboard.last_computed_at
    }