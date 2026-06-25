from django.apps import AppConfig


class HomeworkManagementConfig(
    AppConfig
):
    default_auto_field = (
        "django.db.models.BigAutoField"
    )

    name = "homework_management"

    def ready(self):

        import homework_management.signals

        print("<!---- Homework Management App is Running !!!----!>")