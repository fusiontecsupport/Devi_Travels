from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone

class VehicleCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='🚗')
    
    def __str__(self):
        return self.name

class Vehicle(models.Model):
    category = models.ForeignKey(VehicleCategory, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    capacity = models.IntegerField()
    features = models.TextField()
    price_per_km = models.DecimalField(max_digits=10, decimal_places=2)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='vehicles/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} ({self.category.name})"

class Package(models.Model):
    PACKAGE_TYPES = [
        ('local', 'Local City Travel'),
        ('airport', 'Airport Transfer'),
        ('outstation', 'Outstation Trip'),
        ('corporate', 'Corporate Rental'),
        ('wedding', 'Wedding & Events'),
    ]
    
    name = models.CharField(max_length=200)
    package_type = models.CharField(max_length=20, choices=PACKAGE_TYPES)
    description = models.TextField()
    duration = models.CharField(max_length=100)
    distance = models.CharField(max_length=100, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    features = models.TextField()
    is_popular = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name

class Testimonial(models.Model):
    customer_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    review = models.TextField()
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5)
    date_created = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.customer_name} - {self.rating}⭐"

class Booking(models.Model):
    BOOKING_STATUS = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    phone_regex = RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed.")
    
    name = models.CharField(max_length=100)
    mobile = models.CharField(validators=[phone_regex], max_length=17)
    email = models.EmailField(blank=True)
    pickup_location = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    pickup_date = models.DateField()
    pickup_time = models.TimeField()
    vehicle_type = models.CharField(max_length=100)
    passengers = models.IntegerField(default=1)
    number_of_days = models.IntegerField(default=1)
    special_requests = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.pickup_date} ({self.status})"


class ContactSubmission(models.Model):
    """Stores contact/quick booking submissions from the Contact page."""
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
    )

    name = models.CharField(max_length=100)
    mobile = models.CharField(validators=[phone_regex], max_length=17)
    email = models.EmailField(blank=True)
    pickup_location = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    pickup_date = models.DateField()
    pickup_time = models.TimeField()
    vehicle_type = models.CharField(max_length=100)
    passengers = models.IntegerField(default=1)
    number_of_days = models.IntegerField(default=1)
    special_requests = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'Contact Form'
        ordering = ['-created_at']

    def __str__(self):
        return f"Contact from {self.name} on {self.created_at:%Y-%m-%d %H:%M}"

class VisitorCounter(models.Model):
    """Simple visit counter for the website"""
    count = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Visitor Counter"
        verbose_name_plural = "Visitor Counter"
        
    def __str__(self):
        return f"Total Visits: {self.count}"
    
    @classmethod
    def get_total_visits(cls):
        """Get total visits count"""
        counter, created = cls.objects.get_or_create(id=1, defaults={'count': 0})
        return counter.count
    
    @classmethod
    def increment_visits(cls):
        """Increment visit counter by 1"""
        counter, created = cls.objects.get_or_create(id=1, defaults={'count': 0})
        counter.count += 1
        counter.save()
        return counter.count

class VisitorIP(models.Model):
    """Track IP addresses that have visited"""
    ip_address = models.GenericIPAddressField(unique=True)
    last_visit = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"IP: {self.ip_address} - Last visit: {self.last_visit}"
