from django.db import models
from django.utils import timezone
from datetime import timedelta,date

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Supplier(models.Model):
    name = models.CharField(max_length=150)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Drug(models.Model):
    name = models.CharField(max_length=200)
    batch_number = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='drugs')
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, related_name='drugs')
    quantity = models.PositiveIntegerField()
    manufacturing_date = models.DateField()
    expiry_date = models.DateField()

    def is_expired(self):
        """Check if the drug has already expired."""
        return self.expiry_date < timezone.now().date()

    def is_near_expiry(self):
        """Check if the drug will expire within the next 30 days."""
        today = timezone.now().date()
        return today <= self.expiry_date <= today + timedelta(days=30)

    def __str__(self):
        return f"{self.name} (Batch: {self.batch_number})"
        
    
    def expiry_days_remaining(self):
        if self.expiry_date:
            return (self.expiry_date - date.today()).days
        return None
