from django.apps import AppConfig


class AnalyticsPerformanceConfig(AppConfig):
    name = 'analytics_performance'

    def ready(self):

        import analytics_performance.signals

        print("<!---- Analytics & Performance App is Running !!!----!>")
