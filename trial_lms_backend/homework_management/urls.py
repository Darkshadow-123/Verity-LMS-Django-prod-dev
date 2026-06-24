from rest_framework.routers import (
    DefaultRouter
)

from .views import (
    HomeworkRepositoryViewSet,
    HomeworkSubmissionViewSet,
    HomeworkGradingViewSet,
    HomeworkReportViewSet
)

router = DefaultRouter()

router.register(
    r"homeworks",
    HomeworkRepositoryViewSet,
    basename="homeworks"
)

router.register(
    r"submissions",
    HomeworkSubmissionViewSet,
    basename="submissions"
)

router.register(
    r"grading",
    HomeworkGradingViewSet,
    basename="grading"
)

router.register(
    r"reports",
    HomeworkReportViewSet,
    basename="reports"
)

urlpatterns = router.urls