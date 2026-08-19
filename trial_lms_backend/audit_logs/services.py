from .models import AuditLog
from schools.models import SchoolUser

def create_audit_log(
    *,
    user,
    action,
    object_type,
    object_id,
    metadata=None,
    object_repr="",
    content_type=None,
    **kwargs
):
    school_user = SchoolUser.objects.filter(user=user).first()
    school = school_user.school if school_user else None

    meta = metadata or {}
    meta['object_type'] = object_type

    AuditLog.objects.create(
        user=user,
        school=school,
        action=action,
        content_type=content_type,
        object_id=str(object_id),
        object_repr=object_repr,
        metadata=meta,
    )