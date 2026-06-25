from django.conf import settings

from django.core.mail import (
    send_mail
)


class EmailService:

    @staticmethod
    def send_email(
        *,
        recipient,
        subject,
        body
    ):

        send_mail(
            subject=subject,
            message=body,
            from_email=(
                settings.DEFAULT_FROM_EMAIL
            ),
            recipient_list=[
                recipient
            ],
            fail_silently=False
        )