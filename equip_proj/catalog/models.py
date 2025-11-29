from django.db import models
from django.core.validators import FileExtensionValidator

class Site(models.Model):
    """Площадка/комплекс"""
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Workshop(models.Model):
    """Цех внутри площадки"""
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name="workshops")
    name = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.site} — {self.name}"

class EquipmentType(models.Model):
    """Тип оборудования. Хранит список характеристик (имён), по которым ищем/вводим."""
    name = models.CharField(max_length=200)
    characteristic_names = models.TextField(
        blank=True,
        help_text="Через запятую: 'Мощность,Год выпуска,Производитель'"
    )

    def get_characteristics(self):
        return [c.strip() for c in (self.characteristic_names or "").split(",") if c.strip()]

    def __str__(self):
        return self.name

class Equipment(models.Model):
    name = models.CharField(max_length=250)
    type = models.ForeignKey(EquipmentType, on_delete=models.PROTECT, related_name="equipments")
    site = models.ForeignKey(Site, on_delete=models.PROTECT, related_name="equipments")
    workshop = models.ForeignKey(Workshop, on_delete=models.SET_NULL, null=True, blank=True, related_name="equipments")
    serial_number = models.CharField(max_length=200, blank=True)
    attributes = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_attr(self, name):
        return self.attributes.get(name)

    def __str__(self):
        return f"{self.name} ({self.type})"

class PassportFile(models.Model):
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name="passports")
    file = models.FileField(upload_to="passports/",
                            validators=[FileExtensionValidator(['pdf','jpg','jpeg','png','tiff'])])
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Passport of {self.equipment} ({self.file.name})"
