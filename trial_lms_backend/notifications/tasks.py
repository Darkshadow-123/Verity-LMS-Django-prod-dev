"""
notifications/tasks.py

Notification Queue

Queue Name:
notifications

Responsibilities

- In-app notifications
- Email notifications
- Homework reminders
- Assessment alerts
- Content alerts

Future

- SMS
- Push
- WhatsApp
"""

from celery import shared_task

#==============================
# Generic Notification Creator
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={
        "max_retries": 5
    }
)
def create_notification_task(
    self,
    student_id,
    title,
    message,
    notification_type
):
    """
    Create in-app notification.
    """

    from users.models import User

    from notifications.services.notification_service import (
        NotificationService
    )

    student = (
        User.objects.get(
            pk=student_id
        )
    )

    notification = (
        NotificationService
        .create_notification(
            student=student,
            title=title,
            message=message,
            notification_type=
                notification_type
        )
    )

    return notification.id

#==============================
# Email Task
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={
        "max_retries": 5
    }
)
def send_email_notification(
    self,
    recipient,
    subject,
    body
):
    """
    Background email sender.
    """

    from notifications.services.email_service import (
        EmailService
    )

    EmailService.send_email(
        recipient=recipient,
        subject=subject,
        body=body
    )

    return (
        f"Email sent to "
        f"{recipient}"
    )

#==============================
# Queue HomeWork Reminder
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={
        "max_retries": 5
    }
)
def queue_homework_reminders(
    self
):
    """
    Periodic task executed by
    Celery Beat.

    Finds homework submissions
    that require reminders and
    queues notification jobs.
    """

    from notifications.services.reminder_service import (
        ReminderService
    )

    return (
        ReminderService
        .queue_homework_reminders()
    )


#==============================
# Homework Reminder
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True
)
def send_homework_reminder(
    self,
    submission_id
):
    """
    Homework due reminder.
    """

    from homework_management.models import (
        HomeworkSubmission
    )

    submission = (
        HomeworkSubmission.objects
        .select_related(
            "student",
            "homework"
        )
        .get(
            pk=submission_id
        )
    )

    title = (
        "Homework Reminder"
    )

    message = (
        f"{submission.homework.title} "
        f"is due soon."
    )

    create_notification_task.delay(
        submission.student.id,
        title,
        message,
        "HOMEWORK"
    )

    if submission.student.email:

        send_email_notification.delay(
            submission.student.email,
            title,
            message
        )

    return True

#==============================
# Homework Graded
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True
)
def notify_homework_graded(
    self,
    submission_id
):
    """
    Notify student when graded.
    """

    from homework_management.models import (
        HomeworkSubmission
    )

    submission = (
        HomeworkSubmission.objects
        .select_related(
            "student",
            "homework"
        )
        .get(
            pk=submission_id
        )
    )

    title = (
        "Homework Graded"
    )

    message = (
        f"{submission.homework.title} "
        f"has been graded."
    )

    create_notification_task.delay(
        submission.student.id,
        title,
        message,
        "HOMEWORK"
    )

#==============================
# Assessment Published
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True
)
def notify_assessment_open(
    self,
    assessment_id
):
    """
    Notify assigned students.
    """

    from assessment_management.models import (
        Assessment
    )

    assessment = (
        Assessment.objects
        .prefetch_related(
            "students"
        )
        .get(
            pk=assessment_id
        )
    )

    for student in (
        assessment.students.all()
    ):

        create_notification_task.delay(
            student.id,
            "New Assessment",
            assessment.title,
            "ASSESSMENT"
        )

    return True

#==============================
# Assessment Closing Reminder
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True
)
def notify_assessment_closing(
    self,
    assessment_id
):
    """
    Notify students before deadline.
    """

    from assessment_management.models import (
        Assessment
    )

    assessment = (
        Assessment.objects
        .prefetch_related(
            "students"
        )
        .get(
            pk=assessment_id
        )
    )

    for student in (
        assessment.students.all()
    ):

        create_notification_task.delay(
            student.id,
            "Assessment Closing Soon",
            assessment.title,
            "ASSESSMENT"
        )

    return True

#==============================
# New Module Published
#==============================

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True
)
def notify_new_content(
    self,
    module_id
):
    """
    Notify students when
    content becomes available.
    """

    from content_management.models import (
        Module
    )

    module = (
        Module.objects
        .select_related(
            "chapter"
        )
        .get(
            pk=module_id
        )
    )

    subject = (
        module.chapter.subject
    )

    students = (
        subject.student_assignments.all()
    )

    for student in students:

        create_notification_task.delay(
            student.id,
            "New Content Available",
            module.title,
            "CONTENT"
        )

    return True