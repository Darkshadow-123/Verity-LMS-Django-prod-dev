from django.utils import timezone

from rest_framework import status
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from common.permissions import (
    IsTeacher,
    IsStudent
)

from .models import (
    HomeworkRepository,
    HomeworkSubmission,
    HomeworkReport
)

from .serializers import (
    HomeworkRepositorySerializer,
    HomeworkSubmissionSerializer,
    HomeworkGradingSerializer,
    HomeworkReportSerializer,
    HomeworkReportDetailSerializer
)

from .services.report_service import (
    refresh_homework_report
)

print("<!---- Initializing Homework_management Views... ----!>")

## Teacher
class HomeworkRepositoryViewSet(
    viewsets.ModelViewSet
):
    """
    Teacher creates homework.
    """

    queryset = (
        HomeworkRepository.objects
        .select_related(
            "module",
            "grade",
            "subject",
            "created_by"
        )
    )

    serializer_class = (
        HomeworkRepositorySerializer
    )

    permission_classes = [
        IsTeacher
    ]

    def perform_create(
        self,
        serializer
    ):
        serializer.save(
            created_by=self.request.user
        )

##Student
class HomeworkSubmissionViewSet(
    viewsets.ModelViewSet
):
    """
    Student homework submissions.
    """

    serializer_class = (
        HomeworkSubmissionSerializer
    )

    permission_classes = [
        IsStudent
    ]

    def get_queryset(self):

        return (
            HomeworkSubmission.objects
            .select_related(
                "student",
                "homework"
            )
            .filter(
                student=self.request.user
            )
        )

    def perform_create(
        self,
        serializer
    ):
        serializer.save(
            student=self.request.user,
            status="SUBMITTED",
            submitted_at=timezone.now()
        )

    def perform_update(
        self,
        serializer
    ):
        serializer.save(
            status="SUBMITTED"
        )

## Teacher Grading
class HomeworkGradingViewSet(
    viewsets.ModelViewSet
):
    """
    Teacher grading endpoint.
    """

    queryset = (
        HomeworkSubmission.objects
        .select_related(
            "student",
            "homework"
        )
    )

    serializer_class = (
        HomeworkGradingSerializer
    )

    permission_classes = [
        IsTeacher
    ]

    http_method_names = [
        "get",
        "patch",
        "put"
    ]

    def perform_update(
        self,
        serializer
    ):
        submission = serializer.save(
            status="GRADED",
            graded_at=timezone.now()
        )

        refresh_homework_report(
            submission.homework
        )

## Homework analytics report:

class HomeworkReportViewSet(
    viewsets.ReadOnlyModelViewSet
):
    """
    Homework analytics reports.
    """

    queryset = (
        HomeworkReport.objects
        .select_related(
            "homework"
        )
    )

    permission_classes = [
        IsTeacher
    ]

    def get_serializer_class(self):

        if self.action == "retrieve":
            return (
                HomeworkReportDetailSerializer
            )

        return (
            HomeworkReportSerializer
        )

    @action(
        detail=True,
        methods=["get"]
    )
    def detailed(
        self,
        request,
        pk=None
    ):
        report = self.get_object()

        serializer = (
            HomeworkReportDetailSerializer(
                report
            )
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )
    
print("<!---- Initialized Homework_management Views!!! ----!>")