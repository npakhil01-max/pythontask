from django.db import models

def upload_employee_photo(instance, filename):
    return f"employee_photos/{instance.email}/{filename}"

class Employee(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    photo = models.ImageField(upload_to=upload_employee_photo, blank=True, null=True)

    def __str__(self):
        return self.name
