from django.db import models
from django.contrib.auth.models import User
from datetime import datetime,time
# Create your models here.



class BusinessListing(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]

    vendor = models.ForeignKey(User, on_delete=models.CASCADE)
    business_name = models.CharField(max_length=255)
    address = models.TextField()
    campus = models.CharField(max_length=100)
    business_type = models.CharField(max_length=100)
    price_range = models.CharField(max_length=100)
    business_open = models.TimeField(default=time(8, 0))   # 08:00
    business_close = models.TimeField(default=time(19, 0))  # 19:00
    image = models.ImageField(upload_to="business_images/")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.business_name


    @property
    def is_open_now(self):
        now = datetime.now().time()
        return self.business_open <= now <= self.business_close