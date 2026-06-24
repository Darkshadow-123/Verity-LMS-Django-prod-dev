class SchoolFilterMixin:
    """
    Automatically inject school filtering into APIs
    """

    def perform_create(self, serializer):

        user = self.request.user

        if hasattr(serializer.Meta.model, "school"):
            serializer.save(school=user.school)
        else:
            serializer.save()