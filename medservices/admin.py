from django.contrib import admin
from .models import Service, Appointment


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "doctor", "get_doctor_specialty")
    list_filter = ("price", "doctor__specialty")
    search_fields = ("name", "description", "doctor__first_name", "doctor__last_name")
    list_editable = ("price",)
    ordering = ("name",)

    def get_doctor_specialty(self, obj):
        return obj.doctor.specialty

    get_doctor_specialty.short_description = "Специальность врача"


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "patient",
        "service",
        "doctor",
        "time_date",
        "get_patient_phone",
    )
    list_filter = ("time_date", "doctor__specialty", "service")
    search_fields = (
        "patient__email",
        "patient__first_name",
        "patient__last_name",
        "doctor__first_name",
        "doctor__last_name",
        "service__name",
    )
    date_hierarchy = "time_date"
    ordering = ("-time_date",)

    def get_patient_phone(self, obj):
        return obj.patient.phone

    get_patient_phone.short_description = "Телефон пациента"
