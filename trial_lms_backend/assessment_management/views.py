# assessment_management/views.py

from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from common.permissions import (
    IsTeacher,
    IsStudent
)

from .models import (
    MCQPool,
    Assessment,
    MCQBatch,
    StudentAttempt,
    AssessmentSubmission
)

from .serializers import (
    MCQPoolSerializer,
    AssessmentSerializer,
    MCQBatchSerializer,
    StudentBatchSerializer,
    StudentAttemptSerializer,
    AssessmentSubmissionSerializer
)

from .services.batch_service import (
    generate_batches_for_class
)

from .services.scoring_service import (
    calculate_score
)

from .services.submission_service import (
    create_assessment_submission
)

print("<!---- Initializing assessment_management views... ----!>")
##Teacher View

##create & Manage Question bank
class MCQPoolViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        MCQPool.objects
        .select_related(
            "module",
            "created_by"
        )
    )

    serializer_class = (
        MCQPoolSerializer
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

## associate with module

class AssessmentViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        Assessment.objects
        .select_related(
            "module"
        )
    )

    serializer_class = (
        AssessmentSerializer
    )

    permission_classes = [
        IsTeacher
    ]

#Generate MCQ batches

class MCQBatchViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        MCQBatch.objects
        .select_related(
            "assessment",
            "student"
        )
        .prefetch_related(
            "questions"
        )
    )

    serializer_class = (
        MCQBatchSerializer
    )

    permission_classes = [
        IsTeacher
    ]
    ##Endpoint action to generate batches
    @action(
        detail=True,
        methods=["post"],
        url_path="generate-batches"
    )
    def generate_batches(
        self,
        request,
        pk=None
    ):

        assessment = (
            get_object_or_404(
                Assessment,
                pk=pk
            )
        )

        students = list(
            assessment
            .module
            .chapter
            .subject
            .studentsubjectenrollment_set
            .values_list(
                "student",
                flat=True
            )
        )

        if not students:

            return Response(
                {
                    "detail":
                    "No enrolled students found."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        batches = generate_batches_for_class(
            assessment=assessment,
            students=students
        )

        serializer = (
            self.get_serializer(
                batches,
                many=True
            )
        )

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    
##Student Batch View

class StudentBatchViewSet(
    viewsets.ReadOnlyModelViewSet
):

    serializer_class = (
        StudentBatchSerializer
    )

    permission_classes = [
        IsStudent
    ]

    def get_queryset(self):

        return (
            MCQBatch.objects
            .select_related(
                "assessment"
            )
            .prefetch_related(
                "questions"
            )
            .filter(
                student=self.request.user
            )
        )
    
    ##Attempt submission view

   
class StudentAttemptViewSet(
    viewsets.ModelViewSet
):

    serializer_class = (
        StudentAttemptSerializer
    )

    permission_classes = [
        IsStudent
    ]

    def get_queryset(self):

        return (
            StudentAttempt.objects
            .select_related(
                "batch",
                "batch__assessment"
            )
            .filter(
                batch__student=
                self.request.user
            )
        )
    
    ##create attempt:
    def perform_create(
        self,
        serializer
    ):

        attempt = serializer.save()

        score = calculate_score(
            batch=attempt.batch,
            answers=attempt.answers
        )

        attempt.score = score

        attempt.save(
            update_fields=[
                "score"
            ]
        )

        create_assessment_submission(
            attempt
        )

#Student to view assessment result
class AssessmentSubmissionViewSet(
    viewsets.ReadOnlyModelViewSet
):

    serializer_class = (
        AssessmentSubmissionSerializer
    )

    permission_classes = [
        IsStudent
    ]

    def get_queryset(self):

        return (
            AssessmentSubmission.objects
            .select_related(
                "assessment",
                "attempt"
            )
            .filter(
                student=self.request.user
            )
            .order_by(
                "-submitted_at"
            )
        )
    
##Teacher view to see all submission of students

class TeacherAssessmentSubmissionViewSet(
    viewsets.ReadOnlyModelViewSet
):

    serializer_class = (
        AssessmentSubmissionSerializer
    )

    permission_classes = [
        IsTeacher
    ]

    def get_queryset(self):

        return (
            AssessmentSubmission.objects
            .select_related(
                "student",
                "assessment",
                "school"
            )
            .order_by(
                "-submitted_at"
            )
        )
    
print("<!---- Initialized assessment_management views!!! ----!>")