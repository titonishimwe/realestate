from django.db import models
from properties.models import Property
from cars.models import Car

class Booking(models.Model):
    BOOKING_TYPES = [
        ('property', 'Property Visit Booking'),
        ('car', 'Car Rental Booking'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('suggested_time', 'Suggested Alternative Time'),
    ]

    customer_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=50)
    email = models.EmailField(blank=True, null=True)
    booking_date = models.DateField()
    message = models.TextField(blank=True, null=True)
    booking_type = models.CharField(max_length=20, choices=BOOKING_TYPES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    property = models.ForeignKey(Property, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        item = self.property.title if self.property else (self.car.name if self.car else "General")
        return f"{self.customer_name} - {self.get_booking_type_display()} for {item}"
