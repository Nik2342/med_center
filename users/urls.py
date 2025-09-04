from django.urls import path

from users.views import UserRegisterView, UserLoginView, UserLogoutView, ProfileView

app_name = "users"

urlpatterns = [
    path("register/", UserRegisterView.as_view(), name="register"),
    path(
        "login/", UserLoginView.as_view(template_name="users/login.html"), name="login"
    ),
    path(
        "logout/",
        UserLogoutView.as_view(template_name="users/logout.html"),
        name="logout",
    ),
    path("profile/", ProfileView.as_view(), name="profile"),
]
