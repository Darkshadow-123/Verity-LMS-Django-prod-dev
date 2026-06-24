from audit_logs.services import (
    create_audit_log
)


class AuditLogMixin:

    audit_module = None

    def perform_create(
        self,
        serializer
    ):

        instance = serializer.save()

        create_audit_log(
            request=self.request,
            action="CREATE",
            module=self.audit_module,
            object_id=str(instance.pk),
            object_repr=str(instance)
        )

    def perform_update(
        self,
        serializer
    ):

        instance = serializer.save()

        create_audit_log(
            request=self.request,
            action="UPDATE",
            module=self.audit_module,
            object_id=str(instance.pk),
            object_repr=str(instance)
        )

    def perform_destroy(
        self,
        instance
    ):

        create_audit_log(
            request=self.request,
            action="DELETE",
            module=self.audit_module,
            object_id=str(instance.pk),
            object_repr=str(instance)
        )

        instance.delete()