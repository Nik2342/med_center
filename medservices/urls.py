from django.urls import path

from medservices.views import (
    HomeView,
    ServiceListView,
    ServiceDetailView,
    AboutView,
    ContactView,
    AppointmentCreateView,
    AppointmentSuccessView,
)

app_name = "medservices"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("services/", ServiceListView.as_view(), name="services_list"),
    path("services/<int:pk>/", ServiceDetailView.as_view(), name="service_detail"),
    path("about/", AboutView.as_view(), name="about"),
    path("contact/", ContactView.as_view(), name="contact"),
    path("make_appointment/", AppointmentCreateView.as_view(), name="make_appointment"),
    path(
        "appointment_success/",
        AppointmentSuccessView.as_view(),
        name="appointment_success",
    ),
]
