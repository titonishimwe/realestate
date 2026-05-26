from django.db import models

class SiteSettings(models.Model):
    company_name = models.CharField(max_length=150, default="Abib Real Estate")
    logo = models.ImageField(upload_to='branding/', blank=True, null=True)
    primary_color = models.CharField(max_length=7, default="#0d6efd", help_text="HEX color for primary elements, e.g., #0d6efd")
    secondary_color = models.CharField(max_length=7, default="#ffc107", help_text="HEX color for secondary elements, e.g., #ffc107")
    whatsapp_number = models.CharField(max_length=50, default="+250788000000", help_text="Include country code, e.g., +250788000000")
    email = models.EmailField(default="info@abibrealestate.com")
    phone = models.CharField(max_length=50, default="+250788000000")
    address = models.CharField(max_length=255, default="Kigali, Rwanda")
    
    # Hero Section Settings
    hero_title = models.CharField(max_length=200, default="Find Your Dream Home in Kigali")
    hero_subtitle = models.TextField(default="We offer premium properties and car rentals customized to your lifestyle and budget.")
    hero_background = models.ImageField(upload_to='branding/', blank=True, null=True)
    
    # About Section Settings
    about_text = models.TextField(default="We are a leading real estate and vehicle rental agency in Kigali, Rwanda. We specialize in providing verified high-quality properties and reliable vehicles.")
    about_mission = models.TextField(default="To deliver professional, secure, and stress-free real estate services in Rwanda.")
    about_vision = models.TextField(default="To be the most trusted and customer-centric property and car rental hub in East Africa.")
    
    # Social links
    facebook_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return f"Settings for {self.company_name}"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_settings(cls):
        settings, created = cls.objects.get_or_create(pk=1)
        return settings

class Testimonial(models.Model):
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=100, default="Client")
    message = models.TextField()
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Testimonial from {self.name}"
