# views/dashboard_views.py

from rest_framework.views import APIView
from rest_framework.response import Response

from common.permissions import IsAdmin

from ..services.dashboard_service import (
    admin_dashboard
)

print("<!---- Initializing content_management dashboard ViewSet... ----!>")

class AdminDashboardAPIView(
    APIView
):

    permission_classes = [IsAdmin]

    def get(self, request):

        return Response(
            admin_dashboard()
        )
    
print("<!---- Initialized content_management dashboard ViewSet!!! ----!>")