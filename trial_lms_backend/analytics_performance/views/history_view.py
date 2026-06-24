from rest_framework import viewsets

from common.permissions import (
    IsTeacher,
    IsStudent
)

from analytics_performance.models import (
    PerformanceHistory,
    PastPerformanceHistory
)

from serializers.performance_serializer import (
    PerformanceHistorySerializer,
    PastPerformanceHistorySerializer
)

print("<!---- Initializing analytics_performance history_view... ----!>")
class PerformanceHistoryViewSet(
    viewsets.ReadOnlyModelViewSet
):

    serializer_class = (
        PerformanceHistorySerializer
    )

    permission_classes = [
        IsStudent
    ]

    def get_queryset(self):

        return (
            PerformanceHistory.objects
            .select_related(
                "student",
                "subject",
                "module",
                "assessment"
            )
            .filter(
                student=self.request.user
            )
            .order_by(
                "-submitted_at"
            )
        )


class PastPerformanceHistoryViewSet(
    viewsets.ReadOnlyModelViewSet
):

    serializer_class = (
        PastPerformanceHistorySerializer
    )

    permission_classes = [
        IsTeacher
    ]

    def get_queryset(self):

        return (
            PastPerformanceHistory.objects
            .select_related(
                "student",
                "grade",
                "subject",
                "module"
            )
            .order_by(
                "-created_at"
            )
        )
    
print("<!---- Initialized analytics_performance history_view!!! ----!>")