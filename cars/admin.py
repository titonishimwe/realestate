from django.contrib import admin
from .models import Car, CarImage

class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'model', 'transmission', 'rental_price', 'availability', 'featured')
    list_filter = ('brand', 'transmission', 'availability', 'featured')
    search_fields = ('name', 'brand', 'model', 'description')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [CarImageInline]
