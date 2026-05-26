from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from properties.models import Property, PropertyImage
from cars.models import Car, CarImage
from bookings.models import Booking
from .models import SiteSettings, Testimonial
from .forms import (
    PropertyForm, PropertyImageForm, CarForm, CarImageForm,
    SiteSettingsForm, TestimonialForm, BookingStatusForm
)

@login_required
def dashboard_home(request):
    total_properties = Property.objects.count()
    total_cars = Car.objects.count()
    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    
    # Calculate total views
    property_views = Property.objects.aggregate(total=Sum('views_count'))['total'] or 0
    car_views = Car.objects.aggregate(total=Sum('views_count'))['total'] or 0
    total_views = property_views + car_views
    
    # Recent items
    recent_bookings = Booking.objects.all().order_by('-created_at')[:5]
    popular_properties = Property.objects.all().order_by('-views_count')[:5]
    popular_cars = Car.objects.all().order_by('-views_count')[:5]
    
    context = {
        'total_properties': total_properties,
        'total_cars': total_cars,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'total_views': total_views,
        'recent_bookings': recent_bookings,
        'popular_properties': popular_properties,
        'popular_cars': popular_cars,
        'active_tab': 'home',
    }
    return render(request, 'dashboard/home.html', context)

# --- Properties CRUD ---

@login_required
def property_list(request):
    properties = Property.objects.all()
    return render(request, 'dashboard/properties/list.html', {
        'properties': properties,
        'active_tab': 'properties'
    })

@login_required
def property_add(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            property_obj = form.save()
            # Handle additional gallery images
            gallery_images = request.FILES.getlist('gallery_images')
            for img in gallery_images:
                PropertyImage.objects.create(property=property_obj, image=img)
            messages.success(request, f"Property '{property_obj.title}' created successfully!")
            return redirect('dashboard:property_list')
    else:
        form = PropertyForm()
    
    return render(request, 'dashboard/properties/form.html', {
        'form': form,
        'title': 'Add Property',
        'active_tab': 'properties'
    })

@login_required
def property_edit(request, pk):
    property_obj = get_object_or_404(Property, pk=pk)
    
    # Handle image deletion if requested via post
    if request.method == 'POST' and 'delete_image_id' in request.POST:
        image_id = request.POST.get('delete_image_id')
        img_to_delete = get_object_or_404(PropertyImage, id=image_id, property=property_obj)
        img_to_delete.delete()
        messages.success(request, "Gallery image deleted.")
        return redirect('dashboard:property_edit', pk=pk)
        
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=property_obj)
        if form.is_valid():
            form.save()
            # Handle additional images
            gallery_images = request.FILES.getlist('gallery_images')
            for img in gallery_images:
                PropertyImage.objects.create(property=property_obj, image=img)
            messages.success(request, f"Property '{property_obj.title}' updated successfully!")
            return redirect('dashboard:property_list')
    else:
        form = PropertyForm(instance=property_obj)
        
    return render(request, 'dashboard/properties/form.html', {
        'form': form,
        'property': property_obj,
        'title': 'Edit Property',
        'active_tab': 'properties'
    })

@login_required
def property_delete(request, pk):
    property_obj = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        title = property_obj.title
        property_obj.delete()
        messages.success(request, f"Property '{title}' deleted successfully.")
        return redirect('dashboard:property_list')
    return render(request, 'dashboard/confirm_delete.html', {
        'item': property_obj.title,
        'cancel_url': 'dashboard:property_list',
        'active_tab': 'properties'
    })

# --- Cars CRUD ---

@login_required
def car_list(request):
    cars = Car.objects.all()
    return render(request, 'dashboard/cars/list.html', {
        'cars': cars,
        'active_tab': 'cars'
    })

@login_required
def car_add(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            car_obj = form.save()
            # Handle gallery
            gallery_images = request.FILES.getlist('gallery_images')
            for img in gallery_images:
                CarImage.objects.create(car=car_obj, image=img)
            messages.success(request, f"Car '{car_obj.name}' added successfully!")
            return redirect('dashboard:car_list')
    else:
        form = CarForm()
    return render(request, 'dashboard/cars/form.html', {
        'form': form,
        'title': 'Add Vehicle',
        'active_tab': 'cars'
    })

@login_required
def car_edit(request, pk):
    car_obj = get_object_or_404(Car, pk=pk)
    
    if request.method == 'POST' and 'delete_image_id' in request.POST:
        image_id = request.POST.get('delete_image_id')
        img_to_delete = get_object_or_404(CarImage, id=image_id, car=car_obj)
        img_to_delete.delete()
        messages.success(request, "Gallery image deleted.")
        return redirect('dashboard:car_edit', pk=pk)
        
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car_obj)
        if form.is_valid():
            form.save()
            gallery_images = request.FILES.getlist('gallery_images')
            for img in gallery_images:
                CarImage.objects.create(car=car_obj, image=img)
            messages.success(request, f"Car '{car_obj.name}' updated successfully!")
            return redirect('dashboard:car_list')
    else:
        form = CarForm(instance=car_obj)
    return render(request, 'dashboard/cars/form.html', {
        'form': form,
        'car': car_obj,
        'title': 'Edit Vehicle',
        'active_tab': 'cars'
    })

@login_required
def car_delete(request, pk):
    car_obj = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        name = car_obj.name
        car_obj.delete()
        messages.success(request, f"Vehicle '{name}' deleted successfully.")
        return redirect('dashboard:car_list')
    return render(request, 'dashboard/confirm_delete.html', {
        'item': car_obj.name,
        'cancel_url': 'dashboard:car_list',
        'active_tab': 'cars'
    })

# --- Bookings Management ---

@login_required
def booking_list(request):
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'dashboard/bookings/list.html', {
        'bookings': bookings,
        'active_tab': 'bookings'
    })

@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    
    if request.method == 'POST':
        form = BookingStatusForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, f"Booking status updated to {booking.get_status_display()}.")
            return redirect('dashboard:booking_detail', pk=pk)
    else:
        form = BookingStatusForm(instance=booking)
        
    # Generate WhatsApp Link for this booking
    settings = SiteSettings.get_settings()
    whatsapp_num = settings.whatsapp_number.replace('+', '').replace(' ', '')
    
    if booking.booking_type == 'property' and booking.property:
        text = f"Hello {booking.customer_name}, regarding your visit booking for '{booking.property.title}' on {booking.booking_date}. We have reviewed it and the status is currently: {booking.get_status_display().upper()}."
    elif booking.booking_type == 'car' and booking.car:
        text = f"Hello {booking.customer_name}, regarding your booking for '{booking.car.name}' on {booking.booking_date}. We have reviewed it and the status is currently: {booking.get_status_display().upper()}."
    else:
        text = f"Hello {booking.customer_name}, regarding your inquiry request. We are contacting you to discuss details."
        
    import urllib.parse
    encoded_text = urllib.parse.quote(text)
    whatsapp_link = f"https://wa.me/{booking.phone.replace('+', '').replace(' ', '')}?text={encoded_text}"
    
    return render(request, 'dashboard/bookings/detail.html', {
        'booking': booking,
        'form': form,
        'whatsapp_link': whatsapp_link,
        'active_tab': 'bookings'
    })

# --- Site Settings ---

@login_required
def site_settings_edit(request):
    settings = SiteSettings.get_settings()
    if request.method == 'POST':
        form = SiteSettingsForm(request.POST, request.FILES, instance=settings)
        if form.is_valid():
            form.save()
            messages.success(request, "Site settings updated successfully!")
            return redirect('dashboard:site_settings')
    else:
        form = SiteSettingsForm(instance=settings)
    return render(request, 'dashboard/settings.html', {
        'form': form,
        'active_tab': 'settings'
    })

# --- Testimonial CRUD ---

@login_required
def testimonial_list(request):
    testimonials = Testimonial.objects.all()
    return render(request, 'dashboard/testimonials/list.html', {
        'testimonials': testimonials,
        'active_tab': 'testimonials'
    })

@login_required
def testimonial_add(request):
    if request.method == 'POST':
        form = TestimonialForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Testimonial added successfully!")
            return redirect('dashboard:testimonial_list')
    else:
        form = TestimonialForm()
    return render(request, 'dashboard/testimonials/form.html', {
        'form': form,
        'title': 'Add Testimonial',
        'active_tab': 'testimonials'
    })

@login_required
def testimonial_edit(request, pk):
    testimonial = get_object_or_404(Testimonial, pk=pk)
    if request.method == 'POST':
        form = TestimonialForm(request.POST, request.FILES, instance=testimonial)
        if form.is_valid():
            form.save()
            messages.success(request, "Testimonial updated successfully!")
            return redirect('dashboard:testimonial_list')
    else:
        form = TestimonialForm(instance=testimonial)
    return render(request, 'dashboard/testimonials/form.html', {
        'form': form,
        'title': 'Edit Testimonial',
        'active_tab': 'testimonials'
    })

@login_required
def testimonial_delete(request, pk):
    testimonial = get_object_or_404(Testimonial, pk=pk)
    if request.method == 'POST':
        name = testimonial.name
        testimonial.delete()
        messages.success(request, f"Testimonial from '{name}' deleted.")
        return redirect('dashboard:testimonial_list')
    return render(request, 'dashboard/confirm_delete.html', {
        'item': f"Testimonial from {testimonial.name}",
        'cancel_url': 'dashboard:testimonial_list',
        'active_tab': 'testimonials'
    })
