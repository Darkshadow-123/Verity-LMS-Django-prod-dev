from .models import AuditLog


def create_audit_log(
    *,
    user,
    action,
    object_type,
    object_id,
    metadata=None,
):

    AuditLog.objects.create(
        user=user,
        school=user.school,
        action=action,
        object_type=object_type,
        object_id=str(object_id),
        metadata=metadata or {},
    )