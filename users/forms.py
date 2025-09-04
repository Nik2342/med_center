from django.contrib.auth.forms import UserCreationForm
from django.forms import BooleanField, ModelForm, EmailField, CharField
from django.forms import TextInput, EmailInput, PasswordInput

from users.models import User, Patient, Doctor


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs["class"] = "form-control"


class UserRegisterForm(StyleFormMixin, UserCreationForm):
    email = EmailField(widget=EmailInput(attrs={"placeholder": "Email"}))
    first_name = CharField(
        max_length=30, required=True, widget=TextInput(attrs={"placeholder": "Имя"})
    )
    last_name = CharField(
        max_length=30, required=True, widget=TextInput(attrs={"placeholder": "Фамилия"})
    )

    class Meta:
        model = User
        fields = ("email", "first_name", "last_name", "password1", "password2")
        widgets = {
            "password1": PasswordInput(attrs={"placeholder": "Пароль"}),
            "password2": PasswordInput(attrs={"placeholder": "Подтверждение пароля"}),
        }


class PatientProfileForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Patient
        fields = ["phone", "date_of_birth"]
        widgets = {
            "phone": TextInput(attrs={"placeholder": "Телефон"}),
            "date_of_birth": TextInput(attrs={"type": "date"}),
        }


class DoctorProfileForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Doctor
        fields = ["specialty", "experience", "education", "info"]
