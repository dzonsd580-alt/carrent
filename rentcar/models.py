from django.db import models

# Create your models here.

class Car(models.Model):
    name=models.CharField(max_length=255)

    def __str__(self):
        return f'{self.name}'

class Costumer(models.Model):
    first_name=models.CharField(max_length=255, null=True)
    last_name=models.CharField(max_length=255, null=True)
    days=models.IntegerField()
    car=models.ForeignKey(Car, on_delete=models.CASCADE)
    photo=models.ImageField(upload_to='cars/', null=True, blank=True)

    def __str__(self):
        return f'{self.first_name}'

