from django.views.generic import ListView, DetailView, CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Service, Appointment
from .forms import AppointmentForm


class HomeView(TemplateView):
    template_name = "medservices/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["services"] = Service.objects.all()[:10]
        return context


class ServiceListView(ListView):
    model = Service
    template_name = "medservices/services_list.html"
    context_object_name = "services"

    def get_queryset(self):
        return Service.objects.all().select_related("doctor")


class ServiceDetailView(DetailView):
    model = Service
    template_name = "medservices/service_detail.html"
    context_object_name = "service"

    def get_queryset(self):
        return Service.objects.select_related("doctor")


class AboutView(ListView):
    template_name = "medservices/about.html"
    context_object_name = "doctors"

    def get_queryset(self):
        from users.models import Doctor

        return Doctor.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class ContactView(TemplateView):
    template_name = "medservices/contact.html"


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "medservices/make_appointment.html"
    success_url = reverse_lazy("appointment_success")

    def form_valid(self, form):
        form.instance.patient = self.request.user.patient
        return super().form_valid(form)


class AppointmentSuccessView(TemplateView):
    template_name = "medservices/appointment_success.html"
