from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Vehicle(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/')
    engine_capacity = models.IntegerField()
    fuel_type = models.CharField(max_length=50)
    price = models.IntegerField()
    mileage = models.IntegerField()
    transmission = models.CharField(max_length=50)
    body_type = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    sunroof = models.BooleanField(default=False)
    power_seats = models.BooleanField(default=False)
    heated_seats = models.BooleanField(default=False)
    cooled_seats = models.BooleanField(default=False)
    parking_sensors = models.BooleanField(default=False)
    rearview_camera = models.BooleanField(default=False)
    cruise_control = models.BooleanField(default=False)
    adaptive_cruise_control = models.BooleanField(default=False)
    lane_departure_warning = models.BooleanField(default=False)
    def __str__(self):
        return self.name
    

class VehicleImage(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='vehicle_images/')


class ImportRequest(models.Model):
    """Model to store customer import requests"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('reviewing', 'Under Review'),
        ('sourced', 'Vehicle Sourced'),
    ]
    
    VEHICLE_TYPE_CHOICES = [
        ('sedan', 'Sedan'),
        ('suv', 'SUV'),
        ('hatchback', 'Hatchback'),
        ('van', 'Van'),
        ('truck', 'Truck'),
    ]
    
    LOCATION_CHOICES = [
        ('nairobi', 'Nairobi'),
        ('kitengela', 'Kitengela'),
        ('mombasa', 'Mombasa'),
        ('kisumu', 'Kisumu'),
        ('other', 'Other'),
    ]
    
    FUEL_TYPE_CHOICES = [
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('hybrid', 'Hybrid'),
        ('electric', 'Electric'),
    ]
    
    # User (optional for now, can be linked later)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='import_requests')
    
    # Personal Info
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=50, choices=LOCATION_CHOICES)
    
    # Vehicle Specifications
    vehicle_type = models.CharField(max_length=50, choices=VEHICLE_TYPE_CHOICES)
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    min_year = models.IntegerField(validators=[MinValueValidator(2000)])
    max_year = models.IntegerField(validators=[MinValueValidator(2000)])
    
    # Budget & Preferences
    budget_kes = models.BigIntegerField(validators=[MinValueValidator(0)])
    fuel_type = models.CharField(max_length=50, choices=FUEL_TYPE_CHOICES, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    
    # Status & Timestamps
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Import Request'
        verbose_name_plural = 'Import Requests'
    
    def __str__(self):
        return f"{self.full_name} - {self.make} {self.model} ({self.created_at.strftime('%Y-%m-%d')})"


class CustomerProfile(models.Model):
    """Model to store customer profile and contact preferences"""
    
    CONTACT_METHOD_CHOICES = [
        ('whatsapp', 'WhatsApp'),
        ('phone', 'Phone Call'),
        ('gmail', 'Gmail'),
        ('instagram', 'Instagram'),
        ('tiktok', 'TikTok'),
    ]
    
    # User reference (one-to-one relationship)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer_profile')
    
    # Personal Info
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    instagram_handle = models.CharField(max_length=100, blank=True, null=True)
    tiktok_handle = models.CharField(max_length=100, blank=True, null=True)
    
    # Preferred contact method
    preferred_contact_method = models.CharField(max_length=20, choices=CONTACT_METHOD_CHOICES, default='whatsapp')
    
    # Message/comment
    message = models.TextField(blank=True, null=True, help_text="Tell us more about yourself")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Customer Profile'
        verbose_name_plural = 'Customer Profiles'
    
    def __str__(self):
        return f"{self.full_name} - {self.user.email}"
