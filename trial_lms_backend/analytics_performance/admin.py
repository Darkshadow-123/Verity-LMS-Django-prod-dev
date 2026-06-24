from django.contrib import admin

from .models import *

admin.site.register(ResultReport)
admin.site.register(PerformanceHistory)
admin.site.register(PastPerformanceHistory)
admin.site.register(StudentAnalytics)
admin.site.register(ClassAnalytics)
admin.site.register(StudentDashboard)
admin.site.register(StudentSubjectDashboard)
admin.site.register(ClassDashboard)

