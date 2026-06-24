from rest_framework import viewsets

from common.permissions import (
    IsTeacher
)

from analytics_performance.models import (
    ResultReport
)

from analytics_performance.serializers import (
    ResultReportSerializer
)

print("<!---- Initializing analytics_performance result_report_view... ----!>")
class ResultReportViewSet(
    viewsets.ReadOnlyModelViewSet
):

    serializer_class = (
        ResultReportSerializer
    )

    permission_classes = [
        IsTeacher
    ]

    def get_queryset(self):

        return (
            ResultReport.objects
            .select_related(
                "student",
                "grade",
                "subject",
                "chapter",
                "module",
                "assessment"
            )
        )
print("<!---- Initialized analytics_performance result_report_view!!! ----!>")