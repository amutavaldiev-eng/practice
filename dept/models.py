from django.conf import settings
from django.db import models


class Dept(models.Model):
    STATUS_CHOICES = [
        ("unpaid", "Unpaid"),
        ("paid", "Paid"),
    ]
    shop = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    customer = models.CharField(max_length=100)  
    phone = models.CharField(max_length=20, blank=True)  
    amount = models.DecimalField(max_digits=10, decimal_places=2) 
    note = models.CharField(max_length=255, blank=True)  
    created_at = models.DateTimeField(auto_now_add=True) 
    due_date = models.DateField()  
    paid_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="unpaid")
    def __str__(self):
        return f"{self.customer} - {self.amount}"
