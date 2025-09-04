from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    username = None
    email = models.EmailField("email", unique=True)
    image = models.ImageField(
        "Аватар", upload_to="users/avatars/", blank=True, null=True
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.email


class Patient(User):
    phone = models.CharField("Телефон", max_length=20, blank=True, null=True)
    date_of_birth = models.DateField("Дата рождения", blank=True, null=True)

    class Meta:
        verbose_name = "Пациент"
        verbose_name_plural = "Пациенты"

    def __str__(self):
        return f"Пациент: {self.first_name} {self.last_name}"


class Doctor(User):
    specialty = models.CharField("Специальность", max_length=100)
    experience = models.PositiveIntegerField("Опыт работы (лет)", default=0)
    education = models.TextField("Образование", blank=True, null=True, max_length=1000)
    info = models.TextField(
        "О себе",
        blank=True,
        null=True,
        max_length=2000,
        help_text="Краткая информация о враче",
    )

    class Meta:
        verbose_name = "врач"
        verbose_name_plural = "врачи"

    def __str__(self):
        return f"Доктор {self.first_name} {self.last_name}"
