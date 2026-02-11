from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('OWNER', 'Owner'),
        ('TENANT', 'Tenant'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.username


class Society(models.Model):

    name = models.CharField(max_length=100)

    address = models.TextField()

    def __str__(self):
        return self.name
    
class Flat(models.Model):

    flat_number = models.CharField(max_length=10)

    society = models.ForeignKey(Society, on_delete=models.CASCADE)

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="owned_flats",
        limit_choices_to={'role': 'OWNER'}
    )

    tenant = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="rented_flats",
        limit_choices_to={'role': 'TENANT'}
    )

    def __str__(self):
        return self.flat_number


class MaintenanceBill(models.Model):

    STATUS_CHOICES = (
        ('PAID', 'Paid'),
        ('UNPAID', 'Unpaid'),
    )

    flat = models.ForeignKey(Flat, on_delete=models.CASCADE)

    month = models.CharField(max_length=20)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.flat.flat_number} - {self.month}"
