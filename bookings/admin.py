from django.contrib import admin
from .models import Service, Booking

# Register your models here so they show up in the admin panel
admin.site.register(Service)
admin.site.register(Booking)