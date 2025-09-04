from django.db import models
from users.models import Doctor, Patient


class Service(models.Model):
    name = models.CharField("название услуги", max_length=200)

    description = models.TextField("описание услуги")

    price = models.IntegerField("цена")

    image = models.ImageField("изображение услуги", upload_to="services/images/")

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="врач")

    class Meta:
        verbose_name = "услуга"
        verbose_name_plural = "услуги"

    def __str__(self):
        return self.name


class Appointment(models.Model):
    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE, verbose_name="пациент"
    )

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="врач")

    service = models.ForeignKey(
        Service, on_delete=models.CASCADE, verbose_name="услуга"
    )

    time_date = models.DateTimeField("дата и время приема")

    class Meta:
        verbose_name = "запись на прием"
        verbose_name_plural = "записи на прием"

    def __str__(self):
        return f"Запись: {self.patient} -> {self.service}"
