from rest_framework import viewsets

from rest_framework.response import (
    Response
)

from django.shortcuts import (
    get_object_or_404
)

from academics.models import (
    Grade,
    Subject
)

from common.permissions import (
    IsTeacher,
    IsStudent
)

from analytics_performance.services.analytics_service import (
    generate_student_analytics,
    generate_class_analytics
)

print("<!---- Initializing analytics_performance analytics_view... ----!>")

class StudentAnalyticsViewSet(
    viewsets.ViewSet
):

    permission_classes = [
        IsStudent
    ]

    def list(
        self,
        request
    ):

        return Response(
            generate_student_analytics(
                request.user
            )
        )


class ClassAnalyticsViewSet(
    viewsets.ViewSet
):

    permission_classes = [
        IsTeacher
    ]

    def list(
        self,
        request
    ):

        grade_id = (
            request.query_params.get(
                "grade"
            )
        )

        subject_id = (
            request.query_params.get(
                "subject"
            )
        )

        grade = get_object_or_404(
            Grade,
            pk=grade_id
        )

        subject = get_object_or_404(
            Subject,
            pk=subject_id
        )

        return Response(
            generate_class_analytics(
                grade,
                subject
            )
        )
    
print("<!---- Initialized analytics_performance analytics_view!!! ----!>")