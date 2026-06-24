from rest_framework import viewsets

from rest_framework.decorators import (
    action
)

from rest_framework.response import (
    Response
)

from common.permissions import (
    IsStudent,
    IsTeacher
)

from analytics_performance.models import (
    StudentDashboard,
    ClassDashboard
)

from analytics_performance.serializers import (
    StudentDashboardSerializer,
    ClassDashboardSerializer
)

from analytics_performance.services.dashboard_service import (
    get_student_dashboard,
    refresh_student_dashboard
)

from analytics_performance.services.class_dashboard_service import (
    refresh_class_dashboard
)

print("<!---- Initializing analytics_performance dashboard_view... ----!>")

class StudentDashboardViewSet(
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
            get_student_dashboard(
                request.user
            )
        )

    @action(
        detail=False,
        methods=["post"]
    )
    def refresh(
        self,
        request
    ):

        dashboard = (
            refresh_student_dashboard(
                request.user
            )
        )

        serializer = (
            StudentDashboardSerializer(
                dashboard
            )
        )

        return Response(
            serializer.data
        )


class ClassDashboardViewSet(
    viewsets.ViewSet
):

    permission_classes = [
        IsTeacher
    ]

    @action(
        detail=False,
        methods=["post"]
    )
    def refresh(
        self,
        request
    ):

        grade = request.data.get(
            "grade"
        )

        subject = request.data.get(
            "subject"
        )

        dashboard = (
            refresh_class_dashboard(
                grade,
                subject
            )
        )

        serializer = (
            ClassDashboardSerializer(
                dashboard
            )
        )

        return Response(
            serializer.data
        )
    
print("<!---- Initialized analytics_performance dashboard_view!!! ----!>")