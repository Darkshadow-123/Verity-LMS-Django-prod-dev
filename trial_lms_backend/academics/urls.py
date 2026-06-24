from rest_framework.routers import DefaultRouter

from .views import *

router = DefaultRouter()

router.register("streams", StreamViewSet, basename="streams")
router.register("grades", GradeViewSet, basename="grades")
router.register("subjects", SubjectViewSet, basename="subjects")
router.register("teachers", TeacherProfileViewSet, basename="teachers")
router.register("students", StudentProfileViewSet, basename="students")
router.register("teacher-assignments", TeacherAssignmentViewSet, basename="teacher-assignments")
router.register("student-enrollments", StudentEnrollmentViewSet, basename="student-enrollments")

urlpatterns = router.urls