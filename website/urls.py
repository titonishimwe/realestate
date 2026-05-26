from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('properties/', views.properties_list, name='properties_list'),
    path('properties/<slug:slug>/', views.property_detail, name='property_detail'),
    path('cars/', views.cars_list, name='cars_list'),
    path('cars/<slug:slug>/', views.car_detail, name='car_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
