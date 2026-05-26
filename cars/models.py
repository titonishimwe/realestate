from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Car(models.Model):
    TRANSMISSION_CHOICES = [
        ('automatic', 'Automatic'),
        ('manual', 'Manual'),
    ]
    
    FUEL_CHOICES = [
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('hybrid', 'Hybrid'),
        ('electric', 'Electric'),
    ]

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES)
    seats = models.IntegerField(default=5)
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    rental_price = models.DecimalField(max_digits=12, decimal_places=0)  # price per day in RWF
    image = models.ImageField(upload_to='cars/')
    availability = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    description = models.TextField()
    views_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand} {self.model} ({self.name})"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Car.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('website:car_detail', kwargs={'slug': self.slug})

class CarImage(models.Model):
    car = models.ForeignKey(Car, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='cars/gallery/')

    def __str__(self):
        return f"Image for {self.car.name}"
