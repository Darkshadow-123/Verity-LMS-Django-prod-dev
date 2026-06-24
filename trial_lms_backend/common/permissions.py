from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == "ADMIN"
        )


class IsTeacher(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == "TEACHER"
        )


class IsStudent(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == "STUDENT"
        )
    

class IsAssignedTeacher(BasePermission):
    """
    Teacher can only manage content
    for assigned subjects.
    """

    def has_object_permission(
        self,
        request,
        view,
        obj
    ):

        teacher = request.user.teacher_profile

        if hasattr(obj, "subject"):

            return obj.subject.teacher_assignments.filter(
                teacher=teacher
            ).exists()

        if hasattr(obj, "chapter"):

            return obj.chapter.subject.teacher_assignments.filter(
                teacher=teacher
            ).exists()

        if hasattr(obj, "module"):

            return obj.module.chapter.subject.teacher_assignments.filter(
                teacher=teacher
            ).exists()

        return False