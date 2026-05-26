import os
import django
from django.core.files.base import ContentFile
import urllib.request

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User
from properties.models import Property, PropertyImage
from cars.models import Car
from dashboard.models import SiteSettings, Testimonial

def download_image(url):
    """Downloads an image using standard urllib and returns a ContentFile."""
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as response:
            filename = url.split("/")[-1].split("?")[0]
            if not filename.endswith(('.jpg', '.jpeg', '.png')):
                filename = "sample.jpg"
            return ContentFile(response.read(), name=filename)
    except Exception as e:
        print(f"Failed to download image from {url}: {e}")
    return None

def seed_database():
    print("Starting database seeding...")

    # 1. Create Superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'adminpass')
        print("-> Created superuser: admin / adminpass")
    else:
        print("-> Superuser 'admin' already exists.")

    # 2. Setup Site Settings
    settings = SiteSettings.get_settings()
    settings.company_name = "Abib Real Estate & Rentals"
    settings.whatsapp_number = "+250788000000"
    settings.phone = "+250 788 000 000"
    settings.email = "contact@abibrealestate.rw"
    settings.address = "KN 3 Rd, Kacyiru, Kigali, Rwanda"
    settings.hero_title = "Find Verified Homes & Car Rentals in Kigali"
    settings.hero_subtitle = "We specialize in secure, physical-verification property transactions and reliable self-drive vehicle hire across Rwanda."
    settings.about_text = "Established in Kigali, Abib Real Estate & Rentals has built a solid reputation for transparency and efficiency. We eliminate search risk by physically inspecting every property on our platform, providing verified title documentation support, and managing a clean fleet of well-maintained rental vehicles."
    settings.about_mission = "To provide premium, scam-free, and highly transparent real estate matching and vehicle rental services in Rwanda using mobile-first communication models."
    settings.about_vision = "To become Rwanda's most trusted real estate ecosystem for international investors, local tenants, and business travelers."
    settings.primary_color = "#198754"  # Forest green for premium local feel
    settings.secondary_color = "#fd7e14" # Orange accent
    
    # Optional branding images download
    logo_file = download_image("https://images.unsplash.com/photo-1549517045-bc93de075e53?w=100&auto=format&fit=crop&q=80")
    if logo_file:
        settings.logo = logo_file
        
    hero_bg = download_image("https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=1200&auto=format&fit=crop&q=80")
    if hero_bg:
        settings.hero_background = hero_bg
        
    settings.save()
    print("-> Site settings updated successfully.")

    # 3. Create Testimonials
    if not Testimonial.objects.exists():
        testimonials_data = [
            {
                "name": "Jean-Pierre Mugisha",
                "role": "Expats Consultant",
                "message": "Finding a reliable apartment in Kacyiru was stress-free with Abib. They showed me three physically verified places in one afternoon, and we finalized terms directly on WhatsApp within an hour."
            },
            {
                "name": "Sarah Henderson",
                "role": "NGO Project Manager",
                "message": "We rented a Toyota RAV4 for three months for our field operations in Kibuye. The vehicle was in perfect condition and the daily rate was highly competitive. Excellent support team."
            },
            {
                "name": "David Kabera",
                "role": "Property Owner",
                "message": "I listed my commercial office spaces in Remera on Abib, and they found verified tenants within two weeks. The dashboard is clean, and the lead notifications are fast."
            }
        ]
        for t in testimonials_data:
            Testimonial.objects.create(name=t['name'], role=t['role'], message=t['message'])
        print("-> Testimonials created.")

    # 4. Create Mock Properties
    if not Property.objects.exists():
        properties_data = [
            {
                "title": "Modern 4-Bedroom Villa in Nyarutarama",
                "property_type": "house",
                "listing_type": "sale",
                "price": 240000000,
                "district": "Nyarutarama",
                "sector": "Remera",
                "bedrooms": 4,
                "bathrooms": 4,
                "area_size": 350,
                "description": "This premium modern villa is situated in Kigali's most prestigious residential neighborhood, Nyarutarama. It boasts 4 spacious bedrooms, all ensuite, a fully fitted modern kitchen, a private swimming pool, landscaped garden, and parking space for up to 4 cars. It offers a beautiful panoramic view of the Kigali golf course.",
                "img_url": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800&auto=format&fit=crop&q=80",
                "featured": True,
                "furnished": True,
                "parking": True,
                "near_road": True,
                "near_city_center": False
            },
            {
                "title": "Luxury 2-Bedroom Serviced Apartment in Kimihurura",
                "property_type": "apartment",
                "listing_type": "rent",
                "price": 1200000,
                "district": "Kimihurura",
                "sector": "Kimihurura",
                "bedrooms": 2,
                "bathrooms": 2,
                "area_size": 120,
                "description": "Beautiful fully furnished apartment in Kimihurura. High-speed internet connection, backup generator, water tanks, 24/7 armed security, daily housekeeping service, and access to a shared rooftop terrace offering great views of Kigali City center. Located walking distance to Kigali's best restaurants.",
                "img_url": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=800&auto=format&fit=crop&q=80",
                "featured": True,
                "furnished": True,
                "parking": True,
                "near_road": True,
                "near_city_center": True
            },
            {
                "title": "Commercial Land Plot in Kicukiro",
                "property_type": "plot",
                "listing_type": "sale",
                "price": 85000000,
                "district": "Kicukiro",
                "sector": "Kagarama",
                "bedrooms": None,
                "bathrooms": None,
                "area_size": 800,
                "description": "Zoned commercial plot of 800 sqm located along the main asphalt road in Kicukiro. Ideal for constructing multi-unit residential apartments or a commercial warehouse building. Electricity and water access points are already on-site. Land title deeds (UPI) are clean and ready for direct transfer.",
                "img_url": "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=800&auto=format&fit=crop&q=80",
                "featured": True,
                "furnished": False,
                "parking": False,
                "near_road": True,
                "near_city_center": False
            },
            {
                "title": "Spacious Office Space in Kacyiru",
                "property_type": "office",
                "listing_type": "rent",
                "price": 2500000,
                "district": "Kacyiru",
                "sector": "Kacyiru",
                "bedrooms": None,
                "bathrooms": 3,
                "area_size": 180,
                "description": "Prime office space located in the diplomatic hub of Kacyiru. The space includes a large open-plan working area, three private partition offices, reception hall, kitchenette, and restrooms. Secure private parking space allocated, fiber optic internet readiness, and nearby access to ministries and embassies.",
                "img_url": "https://images.unsplash.com/photo-1497366216548-37526070297c?w=800&auto=format&fit=crop&q=80",
                "featured": False,
                "furnished": False,
                "parking": True,
                "near_road": True,
                "near_city_center": True
            }
        ]
        
        for p in properties_data:
            prop = Property(
                title=p['title'],
                property_type=p['property_type'],
                listing_type=p['listing_type'],
                price=p['price'],
                district=p['district'],
                sector=p['sector'],
                bedrooms=p['bedrooms'],
                bathrooms=p['bathrooms'],
                area_size=p['area_size'],
                description=p['description'],
                featured=p['featured'],
                furnished=p['furnished'],
                parking=p['parking'],
                near_road=p['near_road'],
                near_city_center=p['near_city_center']
            )
            img = download_image(p['img_url'])
            if img:
                prop.featured_image = img
            else:
                # Create a small dummy fallback red square image to avoid crash
                fallback = ContentFile(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15c4\x00\x00\x00\rIDATx\x9cc`\x00\x00\x00\x02\x00\x01H\xaf\xa4q\x00\x00\x00\x00IEND\xaeB`\x82', name="fallback.png")
                prop.featured_image = fallback
            prop.save()
            print(f"  + Added property: {prop.title}")
            
            # Add a couple of gallery images
            gallery_urls = [
                "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=600&auto=format&fit=crop&q=80",
                "https://images.unsplash.com/photo-1600566753376-12c8ab7fb75b?w=600&auto=format&fit=crop&q=80"
            ]
            for g_url in gallery_urls:
                g_img = download_image(g_url)
                if g_img:
                    PropertyImage.objects.create(property=prop, image=g_img)
                else:
                    fallback_g = ContentFile(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15c4\x00\x00\x00\rIDATx\x9cc`\x00\x00\x00\x02\x00\x01H\xaf\xa4q\x00\x00\x00\x00IEND\xaeB`\x82', name="fallback.png")
                    PropertyImage.objects.create(property=prop, image=fallback_g)
        print("-> Properties database seeded.")

    # 5. Create Mock Cars
    if not Car.objects.exists():
        cars_data = [
            {
                "name": "Toyota RAV4 SUV 2018",
                "brand": "Toyota",
                "model": "RAV4",
                "transmission": "automatic",
                "seats": 5,
                "fuel_type": "petrol",
                "rental_price": 45000,
                "description": "Extremely reliable Toyota RAV4 4WD. Perfect for Kigali city drive and weekend road trips upcountry (Volcanoes Park, Akagera, Lake Kivu). Fully airconditioned, bluetooth connection, spacious luggage space, and low fuel consumption. Self-drive or driver-assisted options.",
                "img_url": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?w=800&auto=format&fit=crop&q=80",
                "featured": True
            },
            {
                "name": "Toyota Land Cruiser Prado TX-L",
                "brand": "Toyota",
                "model": "Prado",
                "transmission": "automatic",
                "seats": 7,
                "fuel_type": "diesel",
                "rental_price": 90000,
                "description": "Premium 7-seater Toyota Prado, high ground clearance, fully operational 4x4. Excellent performance in hilly rural terrains of Rwanda. Comes with premium leather seats, sunroof, and comprehensive insurance coverage. Standard choice for business delegations and NGO travels.",
                "img_url": "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?w=800&auto=format&fit=crop&q=80",
                "featured": True
            }
        ]
        for c in cars_data:
            car = Car(
                name=c['name'],
                brand=c['brand'],
                model=c['model'],
                transmission=c['transmission'],
                seats=c['seats'],
                fuel_type=c['fuel_type'],
                rental_price=c['rental_price'],
                description=c['description'],
                featured=c['featured']
            )
            img = download_image(c['img_url'])
            if img:
                car.image = img
            else:
                fallback_c = ContentFile(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15c4\x00\x00\x00\rIDATx\x9cc`\x00\x00\x00\x02\x00\x01H\xaf\xa4q\x00\x00\x00\x00IEND\xaeB`\x82', name="fallback.png")
                car.image = fallback_c
            car.save()
            print(f"  + Added vehicle: {car.name}")
        print("-> Vehicle database seeded.")

    print("Database seeding completed successfully!")

if __name__ == '__main__':
    seed_database()
