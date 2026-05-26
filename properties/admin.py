from django.contrib import admin
from .models import Property, PropertyImage

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'property_type', 'listing_type', 'price', 'district', 'status', 'featured')
    list_filter = ('property_type', 'listing_type', 'status', 'featured', 'district')
    search_fields = ('title', 'description', 'sector')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [PropertyImageInline]
