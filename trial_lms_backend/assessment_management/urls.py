from rest_framework.routers import DefaultRouter

from .views import *

router = DefaultRouter()

router.register("mcq-pool", MCQPoolViewSet, basename="mcq-pool")
router.register("assessments", AssessmentViewSet, basename="assessments")
router.register("batches", MCQBatchViewSet,basename="batches")
router.register("attempts", StudentAttemptViewSet, basename="attempts")

urlpatterns = router.urls