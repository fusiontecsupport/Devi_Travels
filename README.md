# Devi Travels - Car Rental Website

A modern Django-based website for Devi Travels, a car rental service in Chennai, Tamil Nadu.

## Features

- **Responsive Design**: Mobile-first approach with Bootstrap 5
- **Modern UI**: Clean, professional design with smooth animations
- **Booking System**: Complete booking form with validation
- **Fleet Management**: Showcase different vehicle categories
- **Package Management**: Various travel packages and pricing
- **Testimonials**: Customer reviews and ratings
- **Contact System**: Multiple contact options including WhatsApp

## Vehicle Categories

- 🚗 Economy Cars (Swift, WagonR, i10)
- 🚙 Sedans (Dzire, Etios, AURA, CIAZ)
- 🚐 SUVs & MUVs (Innova, KIA Carens, Ertiga)
- 🏆 Luxury Cars (Innova Crysta, HYcross, BMW, Audi, Mercedes)
- 🚌 Tempo Travellers (12-17 Seater AC)
- 🚌 Buses (40-52 Seater AC & Non-AC)

## Services

- Local City Travel (Hourly/Daily packages)
- Chennai Airport Pickup & Drop
- Outstation Trips (One-way & Round trips)
- Corporate Car Rentals
- Wedding & Event Car Rentals

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser:
```bash
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

6. Visit http://127.0.0.1:8000 to view the website

## Admin Panel

Access the admin panel at http://127.0.0.1:8000/admin to manage:
- Vehicle categories and vehicles
- Packages and pricing
- Customer testimonials
- Booking requests

## Contact Information

- **Phone**: +91 98765 43210
- **Email**: devitours2023@gmail.com
- **WhatsApp**: +91 98765 43210
- **Address**: Chennai, Tamil Nadu

## Tagline

*"Drive with Trust. Ride with Comfort."*

## Technology Stack

- Django 4.2.7
- Bootstrap 5.3.0
- Font Awesome 6.4.0
- Google Fonts (Poppins)
- SQLite Database
- Whitenoise for static files
