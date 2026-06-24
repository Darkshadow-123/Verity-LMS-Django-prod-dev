from rest_framework import serializers

from .models import *

print("<!---- Initializing analytics_performance serializers... ----!>")

class ResultReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResultReport
        fields = "__all__"


class PerformanceHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = PerformanceHistory
        fields = "__all__"


class PastPerformanceHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = PastPerformanceHistory
        fields = "__all__"


class StudentAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentAnalytics
        fields = "__all__"


class ClassAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassAnalytics
        fields = "__all__"

print("<!---- Initialized analytics_performance serializers!!! ----!>")