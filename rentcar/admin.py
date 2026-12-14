from django.contrib import admin
from .models import Car , Costumer
# Register your models here.


@admin.register(Car)
class CAR(admin.ModelAdmin):
    list_display=['name']

@admin.register(Costumer)
class costumer(admin.ModelAdmin):
    list_display=['first_name', 'last_name', 'days']
    list_filter=['car']

    

