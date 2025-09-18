from django.core.management.base import BaseCommand
from travels.models import VehicleCategory, Vehicle, Package, Testimonial

class Command(BaseCommand):
    help = 'Setup initial data for Devi Travels website'

    def handle(self, *args, **options):
        self.stdout.write('Setting up initial data...')
        
        # Create vehicle categories
        categories_data = [
            {'name': 'Economy Cars', 'description': 'Ideal for solo travelers or short trips', 'icon': '🚗'},
            {'name': 'Sedans', 'description': 'For city rides and airport drops', 'icon': '🚙'},
            {'name': 'SUVs & MUVs', 'description': 'Great for families & long-distance travel', 'icon': '🚐'},
            {'name': 'Luxury Cars', 'description': 'For weddings, VIPs & executive travel', 'icon': '🏆'},
            {'name': 'Tempo Travellers', 'description': 'Perfect for group tours & corporate trips', 'icon': '🚌'},
        ]
        
        for cat_data in categories_data:
            category, created = VehicleCategory.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(f'Created category: {category.name}')

        self.stdout.write(self.style.SUCCESS('Initial data setup completed!'))
