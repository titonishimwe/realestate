from django import forms
from properties.models import Property, PropertyImage
from cars.models import Car, CarImage
from .models import SiteSettings, Testimonial
from bookings.models import Booking

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = [
            'title', 'property_type', 'listing_type', 'price', 'district', 'sector',
            'bedrooms', 'bathrooms', 'area_size', 'description', 'featured_image',
            'status', 'featured', 'furnished', 'parking', 'near_road', 'near_city_center',
            'latitude', 'longitude', 'virtual_tour_url'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'placeholder': 'Price in RWF'}),
            'virtual_tour_url': forms.URLInput(attrs={'placeholder': 'https://3d-tour-link.com'}),
            'latitude': forms.NumberInput(attrs={'placeholder': 'e.g. -1.9441'}),
            'longitude': forms.NumberInput(attrs={'placeholder': 'e.g. 30.0899'}),
        }

class PropertyImageForm(forms.ModelForm):
    class Meta:
        model = PropertyImage
        fields = ['image']

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = [
            'name', 'brand', 'model', 'transmission', 'seats', 'fuel_type',
            'rental_price', 'image', 'availability', 'featured', 'description'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'rental_price': forms.NumberInput(attrs={'placeholder': 'Daily rate in RWF'}),
        }

class CarImageForm(forms.ModelForm):
    class Meta:
        model = CarImage
        fields = ['image']

class SiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = [
            'company_name', 'logo', 'primary_color', 'secondary_color', 'whatsapp_number',
            'email', 'phone', 'address', 'hero_title', 'hero_subtitle', 'hero_background',
            'about_text', 'about_mission', 'about_vision', 'facebook_url', 'instagram_url',
            'linkedin_url', 'twitter_url'
        ]
        widgets = {
            'about_text': forms.Textarea(attrs={'rows': 3}),
            'about_mission': forms.Textarea(attrs={'rows': 2}),
            'about_vision': forms.Textarea(attrs={'rows': 2}),
            'hero_subtitle': forms.Textarea(attrs={'rows': 2}),
            'primary_color': forms.TextInput(attrs={'type': 'color'}),
            'secondary_color': forms.TextInput(attrs={'type': 'color'}),
        }

class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = ['name', 'role', 'message', 'image']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 3}),
        }

class BookingStatusForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
