from django.apps import AppConfig


class AssessmentManagementConfig(AppConfig):
    name = 'assessment_management'

    def ready(self):
            import assessment_management.signals

            print("<!---- Assessment Management App is Running !!!----!>")
