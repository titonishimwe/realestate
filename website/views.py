from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib import messages
from properties.models import Property
from cars.models import Car
from bookings.models import Booking
from bookings.forms import BookingForm
from dashboard.models import SiteSettings, Testimonial
import urllib.parse

def home(request):
    featured_properties = Property.objects.filter(status='available', featured=True)[:6]
    featured_cars = Car.objects.filter(availability=True, featured=True)[:3]
    testimonials = Testimonial.objects.all().order_by('-created_at')[:6]
    
    # Get unique districts and property types that exist in our database for search choices
    districts = Property.DISTRICTS
    property_types = Property.PROPERTY_TYPES
    
    context = {
        'featured_properties': featured_properties,
        'featured_cars': featured_cars,
        'testimonials': testimonials,
        'districts': districts,
        'property_types': property_types,
        'active_page': 'home',
    }
    return render(request, 'website/home.html', context)

def properties_list(request):
    queryset = Property.objects.filter(status='available')
    
    # Search Filters
    q = request.GET.get('q', '')
    if q:
        queryset = queryset.filter(Q(title__icontains=q) | Q(description__icontains=q) | Q(sector__icontains=q))
        
    property_type = request.GET.get('property_type', '')
    if property_type:
        queryset = queryset.filter(property_type=property_type)
        
    listing_type = request.GET.get('listing_type', '')
    if listing_type:
        queryset = queryset.filter(listing_type=listing_type)
        
    district = request.GET.get('district', '')
    if district:
        queryset = queryset.filter(district=district)
        
    price_min = request.GET.get('price_min', '')
    if price_min:
        queryset = queryset.filter(price__gte=price_min)
        
    price_max = request.GET.get('price_max', '')
    if price_max:
        queryset = queryset.filter(price__lte=price_max)
        
    bedrooms = request.GET.get('bedrooms', '')
    if bedrooms:
        queryset = queryset.filter(bedrooms__gte=bedrooms)
        
    furnished = request.GET.get('furnished', '')
    if furnished == 'true':
        queryset = queryset.filter(furnished=True)
        
    parking = request.GET.get('parking', '')
    if parking == 'true':
        queryset = queryset.filter(parking=True)
        
    near_road = request.GET.get('near_road', '')
    if near_road == 'true':
        queryset = queryset.filter(near_road=True)

    near_city_center = request.GET.get('near_city_center', '')
    if near_city_center == 'true':
        queryset = queryset.filter(near_city_center=True)
        
    sort_by = request.GET.get('sort_by', '-created_at')
    if sort_by in ['price', '-price', '-created_at']:
        queryset = queryset.order_by(sort_by)
    else:
        queryset = queryset.order_by('-created_at')
        
    # Pagination
    paginator = Paginator(queryset, 9) # 9 properties per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Settings & Choices
    districts = Property.DISTRICTS
    property_types = Property.PROPERTY_TYPES
    
    # Preserve filter parameters in pagination links
    params = request.GET.copy()
    if 'page' in params:
        del params['page']
        
    context = {
        'page_obj': page_obj,
        'districts': districts,
        'property_types': property_types,
        'url_params': params.urlencode(),
        'active_page': 'properties',
    }
    return render(request, 'website/properties.html', context)

def property_detail(request, slug):
    property_obj = get_object_or_404(Property, slug=slug)
    
    # Increment views count
    property_obj.views_count += 1
    property_obj.save(update_fields=['views_count'])
    
    similar_properties = Property.objects.filter(
        property_type=property_obj.property_type,
        status='available'
    ).exclude(id=property_obj.id)[:3]
    
    settings = SiteSettings.get_settings()
    
    # Generate WhatsApp Link for this Property
    whatsapp_num = settings.whatsapp_number.replace('+', '').replace(' ', '')
    absolute_url = request.build_absolute_uri(property_obj.get_absolute_url())
    price_formatted = f"{property_obj.price:,.0f} RWF"
    message_text = f"Hello {settings.company_name}, I am interested in this property: {property_obj.title} (Price: {price_formatted}) listed at {absolute_url}."
    encoded_message = urllib.parse.quote(message_text)
    whatsapp_link = f"https://wa.me/{whatsapp_num}?text={encoded_message}"
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.booking_type = 'property'
            booking.property = property_obj
            booking.save()
            
            # Create a custom WhatsApp booking redirect link
            visit_date = booking.booking_date.strftime('%Y-%m-%d')
            booking_text = f"Hello {settings.company_name}, I want to book a visit for the property '{property_obj.title}' on {visit_date}. Customer Name: {booking.customer_name}, Phone: {booking.phone}."
            encoded_booking = urllib.parse.quote(booking_text)
            booking_whatsapp_link = f"https://wa.me/{whatsapp_num}?text={encoded_booking}"
            
            context = {
                'property': property_obj,
                'booking_success': True,
                'booking_whatsapp_link': booking_whatsapp_link,
                'customer_name': booking.customer_name,
                'visit_date': visit_date,
            }
            return render(request, 'website/booking_success.html', context)
    else:
        form = BookingForm()
        
    context = {
        'property': property_obj,
        'similar_properties': similar_properties,
        'whatsapp_link': whatsapp_link,
        'form': form,
        'active_page': 'properties',
    }
    return render(request, 'website/property_detail.html', context)

def cars_list(request):
    queryset = Car.objects.filter(availability=True)
    
    brand = request.GET.get('brand', '')
    if brand:
        queryset = queryset.filter(brand__icontains=brand)
        
    transmission = request.GET.get('transmission', '')
    if transmission:
        queryset = queryset.filter(transmission=transmission)
        
    fuel_type = request.GET.get('fuel_type', '')
    if fuel_type:
        queryset = queryset.filter(fuel_type=fuel_type)
        
    seats = request.GET.get('seats', '')
    if seats:
        queryset = queryset.filter(seats__gte=seats)
        
    paginator = Paginator(queryset, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'active_page': 'cars',
    }
    return render(request, 'website/cars.html', context)

def car_detail(request, slug):
    car = get_object_or_404(Car, slug=slug)
    
    # Increment views
    car.views_count += 1
    car.save(update_fields=['views_count'])
    
    settings = SiteSettings.get_settings()
    whatsapp_num = settings.whatsapp_number.replace('+', '').replace(' ', '')
    absolute_url = request.build_absolute_uri(car.get_absolute_url())
    price_formatted = f"{car.rental_price:,.0f} RWF/day"
    message_text = f"Hello {settings.company_name}, I am interested in renting this vehicle: {car.name} (Rate: {price_formatted}) listed at {absolute_url}."
    encoded_message = urllib.parse.quote(message_text)
    whatsapp_link = f"https://wa.me/{whatsapp_num}?text={encoded_message}"
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.booking_type = 'car'
            booking.car = car
            booking.save()
            
            booking_date = booking.booking_date.strftime('%Y-%m-%d')
            booking_text = f"Hello {settings.company_name}, I want to rent the car '{car.name}' starting on {booking_date}. Customer Name: {booking.customer_name}, Phone: {booking.phone}."
            encoded_booking = urllib.parse.quote(booking_text)
            booking_whatsapp_link = f"https://wa.me/{whatsapp_num}?text={encoded_booking}"
            
            context = {
                'car': car,
                'booking_success': True,
                'booking_whatsapp_link': booking_whatsapp_link,
                'customer_name': booking.customer_name,
                'visit_date': booking_date,
            }
            return render(request, 'website/booking_success.html', context)
    else:
        form = BookingForm()
        
    context = {
        'car': car,
        'whatsapp_link': whatsapp_link,
        'form': form,
        'active_page': 'cars',
    }
    return render(request, 'website/car_detail.html', context)

def about(request):
    testimonials = Testimonial.objects.all().order_by('-created_at')[:4]
    return render(request, 'website/about.html', {
        'testimonials': testimonials,
        'active_page': 'about'
    })

def contact(request):
    settings = SiteSettings.get_settings()
    whatsapp_num = settings.whatsapp_number.replace('+', '').replace(' ', '')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        date = request.POST.get('date', '2026-01-01') # placeholder or today
        message = request.POST.get('message')
        
        # Save as a general Booking without property or car
        booking = Booking.objects.create(
            customer_name=name,
            phone=phone,
            email=email,
            booking_date=date,
            message=message,
            booking_type='property', # default classification
            status='pending'
        )
        
        contact_text = f"Hello {settings.company_name}, I have a contact inquiry. Name: {name}, Phone: {phone}, Email: {email}, Message: {message}."
        encoded_contact = urllib.parse.quote(contact_text)
        whatsapp_redirect = f"https://wa.me/{whatsapp_num}?text={encoded_contact}"
        
        context = {
            'booking_success': True,
            'booking_whatsapp_link': whatsapp_redirect,
            'customer_name': name,
            'visit_date': None,
        }
        return render(request, 'website/booking_success.html', context)
        
    return render(request, 'website/contact.html', {
        'active_page': 'contact'
    })
