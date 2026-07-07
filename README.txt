VerityLMS v1.0.00

First Step:- Create Virtual Environment named trial_lms for running backend
 ```python -m venv trial_lms```
second step:- Install Django, rest_framework, djoser & cors-headers
third step:- Initialize database by 
	:- ``` python manage.py makemigrations ```
	:-``` python manage.py migrate ```
	next create superuser in backend to access Django admin dashboard
	:- python manage.py createsuperuser
	   name: admin
	   password: admin123

This is Version 1.0.00 for content management which uses basic Djoser for authentication for user

Currently every Chapter & Lesson is dynamically created by user
It is solely based on teacher perspective

Goals Accomplished:-
-Chapter View & Management
-Authentication required to view content in content_management
-Chapters can be filtered via grade
-Lesson View 7 Management
-Lessons are of 2 types - Quiz & Article
-[optional]- Any person can comment on lessons
- Chapters can be created dynamically by user & create multiple lessons as well

##analytics_performance
- displays enlisted chapters
- user can mark lesson as done

Not Featured:
 - Chapter & Lesson create component is present in single component
 - every user can create chapter/lesson but admin has to update status from DRAFT to published
 - For chapters & Lesson to be published the superuser/admin has to mark as published
 - Roadmap on progress of completed chapters & Lessons
 - Image information extraction to parse as JSON
 - Homework managememnt
 - Assessment creation & Management

Next Version:-
- Integrate MCP module for user to generate chapters & lessons
- Need to build student perspective to view chapter & Lessons
- Need to create a separate quiz component so assessment management can maintain & Create assessment
  content management can published required assessment to the student
- Create separate component for create_chapters & lessons so content generation can directly push to 
  required api based on user's request
  
Command to Run - python manage.py check --deploy


Production Server
$export DJANGO_SETTINGS_MODULE=trial_lms_backend.settings.production
or
$DJANGO_SETTINGS_MODULE=trial_lms_backend.settings.production

$ celery -A config beat -l info

$ celery -A config worker -l info

Run Queues Separately

$ celery -A config worker -Q notifications -l info

$ celery -A config worker -Q analytics -l info


#================================================================
# Basic Commands to run Redis with different port & new container
#================================================================

$ docker run -d --name redis-lms -p 6380:6379 redis

Change port settings to 

"""
CELERY_BROKER_URL = (
    "redis://127.0.0.1:6380/0"
)

CELERY_RESULT_BACKEND = (
    "redis://127.0.0.1:6380/0"
)


CACHES = {
    "default": {
        "BACKEND":
            "django_redis.cache.RedisCache",

        "LOCATION":
            "redis://127.0.0.1:6380/1",
    }
}
"""


#======================
# Basic Commands to run
#======================

# Terminal 1
python manage.py runserver

# Terminal 2
celery -A config worker -l info --pool=solo

# Terminal 3
celery -A config beat -l info

# Terminal 4
celery -A config flower