from django.contrib import admin
from .models import User, Society, Flat, MaintenanceBill

admin.site.register(User)
admin.site.register(Society)
admin.site.register(Flat)
admin.site.register(MaintenanceBill)