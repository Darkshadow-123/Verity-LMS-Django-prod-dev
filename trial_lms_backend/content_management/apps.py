from django.apps import AppConfig


class ContentManagementConfig(AppConfig):
    name = 'content_management'

    def ready(self):
            import content_management.signals

            print("<!---- Content Management App is Running !!!----!>")