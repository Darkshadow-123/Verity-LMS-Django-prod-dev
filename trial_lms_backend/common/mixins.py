class SchoolRoleQueryMixin:

    school_lookup = None

    def get_queryset(self):

        queryset = super().get_queryset()

        user = self.request.user

        if user.role == "ADMIN":
            return queryset.filter(
                **{
                    self.school_lookup:
                    user.school
                }
            )

        if user.role == "TEACHER":
            return queryset.filter(
                **{
                    self.school_lookup:
                    user.school
                }
            )

        if user.role == "STUDENT":
            return queryset.filter(
                **{
                    self.school_lookup:
                    user.school
                }
            )

        return queryset.none()