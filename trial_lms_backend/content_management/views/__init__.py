# content_management/views/__init__.py

from .admin_views import (
    ChapterAdminViewSet,
    ModuleAdminViewSet,
    LessonAdminViewSet
)

from .dashboard_views import (
    AdminDashboardAPIView
)
from .student_views import (
    StudentModuleViewSet,
    StudentLessonViewSet,
    LessonCompletionViewSet,
)

from .teacher_views import (
    TeacherChapterViewSet,
    TeacherModuleViewSet,
    TeacherLessonViewSet,
    )