# common/scopes.py

class SchoolScopedQuerySetMixin:
    """
    Base mixin for multi-school isolation.
    """

    school_lookup = None

    def get_school(self):
        return self.request.user.school

    def get_queryset(self):

        queryset = super().get_queryset()

        if self.request.user.role == "ADMIN":
            return queryset

        if not self.school_lookup:
            return queryset

        return queryset.filter(
            **{
                self.school_lookup: self.get_school()
            }
        )