from rest_framework import viewsets
from rest_framework.response import Response

from common.permissions import IsAdmin, IsTeacher, IsStudent

from .models import *
from .serializers import *
from .services import (
    generate_student_analytics,
    generate_class_analytics
)

##Result Report API

class ResultReportViewSet(viewsets.ModelViewSet):

    queryset = ResultReport.objects.all()
    serializer_class = ResultReportSerializer
    permission_classes = [IsTeacher]


##STUDENT ANALYTICS API

class StudentAnalyticsViewSet(viewsets.ViewSet):

    permission_classes = [IsStudent]

    def list(self, request):

        data = generate_student_analytics(request.user)

        return Response(data)
    
##CLASS ANALYTICS API

class ClassAnalyticsViewSet(viewsets.ViewSet):

    permission_classes = [IsTeacher]

    def list(self, request):

        grade = request.query_params.get("grade")
        subject = request.query_params.get("subject")

        data = generate_class_analytics(grade, subject)

        return Response(data)