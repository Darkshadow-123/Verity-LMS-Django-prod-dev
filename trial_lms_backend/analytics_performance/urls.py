from rest_framework.routers import DefaultRouter

from .views import *

router = DefaultRouter()

router.register("results", ResultReportViewSet, basename="results")
router.register("student-analytics", StudentAnalyticsViewSet, basename="student-analytics")
router.register("class-analytics", ClassAnalyticsViewSet, basename="class-analytics")

urlpatterns = router.urls