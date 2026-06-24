import os


## Edit setting in .Env for choices
ENVIRONMENT = os.getenv(
    "DJANGO_ENV",
    "development"
)

if ENVIRONMENT == "production":
    from .production import *
else:
    from .development import *