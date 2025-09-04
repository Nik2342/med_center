from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, TemplateView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.contrib.auth import login

from users.forms import UserRegisterForm, PatientProfileForm
from users.models import User, Patient


class UserRegisterView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = "users/register.html"
    success_url = reverse_lazy("users:login")

    def form_valid(self, form):
        user = form.save()

        patient = Patient(
            user_ptr=user,
            email=user.email,
            first_name=user.first_name,
            last_name=user.last_name,
            phone=form.cleaned_data.get("phone", ""),
            date_of_birth=form.cleaned_data.get("date_of_birth", None),
        )
        patient.save_base(raw=True)

        login(self.request, user)
        return redirect("medservices:home")


class UserLoginView(LoginView):
    template_name = "users/login.html"

    def get_success_url(self):
        return reverse_lazy("medservices:home")


class UserLogoutView(LogoutView):
    next_page = reverse_lazy("medservices:home")


class ProfileView(LoginRequiredMixin, UpdateView):
    model = Patient
    form_class = PatientProfileForm
    template_name = "users/profile.html"
    success_url = reverse_lazy("users:profile")

    def get_object(self):
        if hasattr(self.request.user, "patient"):
            return self.request.user.patient
        else:
            patient = Patient.objects.create(
                user_ptr=self.request.user,
                email=self.request.user.email,
                first_name=self.request.user.first_name,
                last_name=self.request.user.last_name,
            )
            return patient

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from medservices.models import Appointment

        context["appointments"] = Appointment.objects.filter(
            patient=self.get_object()
        ).select_related("service", "doctor")
        return context
