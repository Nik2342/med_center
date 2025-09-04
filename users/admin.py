from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Patient, Doctor


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("id", "email", "first_name", "last_name", "is_staff", "is_active")
    list_filter = ("is_staff", "is_active", "is_superuser")
    search_fields = ("email", "first_name", "last_name")
    ordering = ("email",)

    # Поля для просмотра и редактирования пользователя
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Персональная информация", {"fields": ("first_name", "last_name", "image")}),
        (
            "Права доступа",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        ("Важные даты", {"fields": ("last_login", "date_joined")}),
    )

    # Поля при создании пользователя
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "first_name",
                    "last_name",
                    "password1",
                    "password2",
                ),
            },
        ),
    )


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        "get_user_id",
        "get_phone",
        "get_date_of_birth",
    )  # Только доступные поля
    # list_filter = ('date_of_birth',)  # Закомментируйте пока
    # search_fields = ('user__email', 'user__first_name', 'user__last_name', 'phone')  # Закомментируйте
    # ordering = ('user__last_name', 'user__first_name')  # Закомментируйте

    def get_user_id(self, obj):
        return obj.user.id if hasattr(obj, "user") else obj.id

    get_user_id.short_description = "ID"

    def get_phone(self, obj):
        return obj.phone

    get_phone.short_description = "Телефон"

    def get_date_of_birth(self, obj):
        return obj.date_of_birth

    get_date_of_birth.short_description = "Дата рождения"


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "first_name", "last_name", "specialty", "experience")
    list_filter = ("specialty", "experience")
    search_fields = ("email", "first_name", "last_name", "specialty")
    ordering = ("specialty", "last_name")
