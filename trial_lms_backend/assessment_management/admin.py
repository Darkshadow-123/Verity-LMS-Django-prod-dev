from django.contrib import admin

from .models import *

admin.site.register(MCQPool)
admin.site.register(MCQBatch)
admin.site.register(Assessment)
admin.site.register(StudentAttempt)