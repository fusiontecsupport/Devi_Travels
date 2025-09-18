from django.contrib import admin
from .models import VehicleCategory, Vehicle, Package, Testimonial, Booking, VisitorCounter

@admin.register(VehicleCategory)
class VehicleCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    search_fields = ['name']

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'capacity', 'price_per_km', 'price_per_day', 'is_available']
    list_filter = ['category', 'is_available']
    search_fields = ['name']

@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ['name', 'package_type', 'price', 'is_popular']
    list_filter = ['package_type', 'is_popular']
    search_fields = ['name']

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'location', 'rating', 'is_featured', 'date_created']
    list_filter = ['rating', 'is_featured']
    search_fields = ['customer_name', 'location']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'mobile', 'pickup_date', 'pickup_time', 'status', 'created_at']
    list_filter = ['status', 'pickup_date']
    search_fields = ['name', 'mobile', 'pickup_location', 'destination']
    readonly_fields = ['created_at']

@admin.register(VisitorCounter)
class VisitorCounterAdmin(admin.ModelAdmin):
    list_display = ['count', 'last_updated']
    readonly_fields = ['count', 'last_updated']
    
    def has_add_permission(self, request):
        """Disable manual addition of visitor counter records"""
        return False
    
    def has_delete_permission(self, request, obj=None):
        """Disable deletion of visitor counter records"""
        return False
