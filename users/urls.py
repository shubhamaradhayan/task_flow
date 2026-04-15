from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from django.urls import path
from users.views.SignupViews import SignupUsers
from users.views.LoginViews import CustomLoginView
from users.views.UserProfile import UserProfile

urlpatterns = [
    # path("login/", TokenObtainPairView.as_view()),
    path("login/", CustomLoginView.as_view()),
    path("refresh/", TokenRefreshView.as_view()),
    path("signup/", SignupUsers.as_view()),
    path("me/", UserProfile.as_view()),
]