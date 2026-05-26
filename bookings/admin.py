from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'phone', 'booking_date', 'booking_type', 'status', 'created_at')
    list_filter = ('booking_type', 'status', 'booking_date')
    search_fields = ('customer_name', 'phone', 'email', 'message')
