from django.urls import path

from rest_framework_simplejwt.views import (
    TokenRefreshView
)

from .auth.views import (
    CustomTokenView
)

from .views import (
    RegisterView,
    ProfileView,
    LogoutView,
)

urlpatterns = [

    path("auth/register/",RegisterView.as_view(),name="register"),

    path("auth/login/",CustomTokenView.as_view(),name="login"),

    path("auth/refresh/",TokenRefreshView.as_view(),name="refresh"),

    path("auth/profile/",ProfileView.as_view(),name="profile"),

    path("auth/logout/",LogoutView.as_view(),name="logout"),
]