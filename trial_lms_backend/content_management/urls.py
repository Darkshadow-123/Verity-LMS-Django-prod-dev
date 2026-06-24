from django.urls import path
from rest_framework.routers import DefaultRouter

from .views.admin_views import *
from .views.teacher_views import *
from .views.student_views import *

router = DefaultRouter()

# ADMIN
router.register(
    r"admin/chapters",
    ChapterAdminViewSet,
    basename="admin-chapters"
)

router.register(
    r"admin/modules",
    ModuleAdminViewSet,
    basename="admin-modules"
)

router.register(
    r"admin/lessons",
    LessonAdminViewSet,
    basename="admin-lessons"
)

# TEACHER
router.register(
    r"teacher/chapters",
    TeacherChapterViewSet,
    basename="teacher-chapters"
)

router.register(
    r"teacher/modules",
    TeacherModuleViewSet,
    basename="teacher-modules"
)

router.register(
    r"teacher/lessons",
    TeacherLessonViewSet,
    basename="teacher-lessons"
)

# STUDENT
router.register(
    r"student/modules",
    StudentModuleViewSet,
    basename="student-modules"
)

router.register(
    r"student/lessons",
    StudentLessonViewSet,
    basename="student-lessons"
)

router.register(
    r"student/completions",
    LessonCompletionViewSet,
    basename="student-completions"
)

urlpatterns = router.urls