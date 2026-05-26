from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Property(models.Model):
    PROPERTY_TYPES = [
        ('house', 'House'),
        ('apartment', 'Apartment'),
        ('plot', 'Plot'),
        ('commercial', 'Commercial Property'),
        ('office', 'Office Space'),
        ('land_farm', 'Land/Farm'),
    ]
    
    LISTING_TYPES = [
        ('sale', 'For Sale'),
        ('rent', 'For Rent'),
    ]
    
    DISTRICTS = [
        ('Nyarutarama', 'Nyarutarama'),
        ('Kimihurura', 'Kimihurura'),
        ('Kacyiru', 'Kacyiru'),
        ('Gisozi', 'Gisozi'),
        ('Remera', 'Remera'),
        ('Kabeza', 'Kabeza'),
        ('Kanombe', 'Kanombe'),
        ('Kibagabaga', 'Kibagabaga'),
        ('Kicukiro', 'Kicukiro'),
        ('Nyamirambo', 'Nyamirambo'),
        ('Other', 'Other Kigali/Rwanda Location'),
    ]
    
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('sold', 'Sold'),
        ('rented', 'Rented'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    property_type = models.CharField(max_length=50, choices=PROPERTY_TYPES)
    listing_type = models.CharField(max_length=50, choices=LISTING_TYPES)
    price = models.DecimalField(max_digits=15, decimal_places=0)  # Price in RWF
    district = models.CharField(max_length=100, choices=DISTRICTS)
    sector = models.CharField(max_length=100)
    bedrooms = models.IntegerField(null=True, blank=True)
    bathrooms = models.IntegerField(null=True, blank=True)
    area_size = models.IntegerField(null=True, blank=True, help_text="Size in Square Meters (sqm)")
    description = models.TextField()
    featured_image = models.ImageField(upload_to='properties/')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    featured = models.BooleanField(default=False)
    furnished = models.BooleanField(default=False)
    parking = models.BooleanField(default=False)
    near_road = models.BooleanField(default=False)
    near_city_center = models.BooleanField(default=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    virtual_tour_url = models.URLField(blank=True, null=True)
    views_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Properties"

    def __str__(self):
        return self.title
        
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Property.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('website:property_detail', kwargs={'slug': self.slug})

class PropertyImage(models.Model):
    property = models.ForeignKey(Property, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='properties/gallery/')
    
    def __str__(self):
        return f"Image for {self.property.title}"
