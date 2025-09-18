from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from .models import Vehicle, VehicleCategory, Package, Testimonial, Booking, VisitorCounter
from .forms import BookingForm, ContactSubmissionForm

def get_client_ip(request):
    """Get the client's IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def track_visitor(request, page_name='/'):
    """No-op: Counting is handled client-side per browser session using sessionStorage."""
    return

def get_visitor_stats():
    """Get visitor statistics for display"""
    return {
        'total_visits': VisitorCounter.get_total_visits(),
    }

def home(request):
    """Home page view"""
    # Track visitor
    track_visitor(request, 'home')
    
    featured_vehicles = Vehicle.objects.filter(is_available=True)[:6]
    popular_packages = Package.objects.filter(is_popular=True)[:4]
    featured_testimonials = Testimonial.objects.filter(is_featured=True)[:3]
    
    # Get visitor stats
    visitor_stats = get_visitor_stats()
    
    context = {
        'featured_vehicles': featured_vehicles,
        'popular_packages': popular_packages,
        'featured_testimonials': featured_testimonials,
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/home.html', context)

def about(request):
    """About page view"""
    track_visitor(request, 'about')
    visitor_stats = get_visitor_stats()
    
    context = {
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/about.html', context)

def fleet(request):
    """Fleet page view"""
    track_visitor(request, 'fleet')
    
    categories = VehicleCategory.objects.all()
    vehicles_by_category = {}
    
    for category in categories:
        vehicles_by_category[category] = Vehicle.objects.filter(
            category=category, 
            is_available=True
        )
    
    visitor_stats = get_visitor_stats()
    
    context = {
        'categories': categories,
        'vehicles_by_category': vehicles_by_category,
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/fleet.html', context)

def packages(request):
    """Packages page view"""
    track_visitor(request, 'packages')
    
    local_packages = Package.objects.filter(package_type='local')
    airport_packages = Package.objects.filter(package_type='airport')
    outstation_packages = Package.objects.filter(package_type='outstation')
    corporate_packages = Package.objects.filter(package_type='corporate')
    wedding_packages = Package.objects.filter(package_type='wedding')
    
    visitor_stats = get_visitor_stats()
    
    context = {
        'local_packages': local_packages,
        'airport_packages': airport_packages,
        'outstation_packages': outstation_packages,
        'corporate_packages': corporate_packages,
        'wedding_packages': wedding_packages,
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/packages.html', context)

def testimonials(request):
    """Testimonials page view"""
    track_visitor(request, 'testimonials')
    
    all_testimonials = Testimonial.objects.all().order_by('-date_created')
    visitor_stats = get_visitor_stats()
    
    context = {
        'testimonials': all_testimonials,
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/testimonials.html', context)

def send_contact_email(contact):
    """Send contact form emails"""
    try:
        # Email to admin
        admin_subject = f'New Contact Request - {contact.name}'
        admin_message = f"""
        New contact request received:
        
        Customer Details:
        Name: {contact.name}
        Mobile: {contact.mobile}
        Email: {contact.email}
        
        Trip Details:
        Pickup Location: {contact.pickup_location}
        Destination: {contact.destination}
        Pickup Date: {contact.pickup_date}
        Pickup Time: {contact.pickup_time}
        Vehicle Type: {contact.vehicle_type}
        Passengers: {contact.passengers}
        No. of Days: {contact.number_of_days}
        
        Special Requests: {contact.special_requests}
        
        Submitted: {contact.created_at}
        """
        
        send_mail(
            admin_subject,
            admin_message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_FORM_RECIPIENT],
            fail_silently=False,
        )
        
        # Email to customer (if email provided)
        if contact.email:
            customer_subject = 'Contact Request Received - Devi Travels'
            customer_message = f"""
            Dear {contact.name},
            
            Thank you for contacting Devi Travels! We have received your inquiry.
            
            Your Request Details:
            Pickup: {contact.pickup_location}
            Destination: {contact.destination}
            Date & Time: {contact.pickup_date} at {contact.pickup_time}
            Vehicle: {contact.vehicle_type}
            Passengers: {contact.passengers}
            No. of Days: {contact.number_of_days}
            
            We will contact you shortly to discuss your requirements.
            
            For immediate assistance, call: +91 98403 78161
            
            Best regards,
            Devi Travels Team
            """
            
            send_mail(
                customer_subject,
                customer_message,
                settings.DEFAULT_FROM_EMAIL,
                [contact.email],
                fail_silently=False,
            )
            
    except Exception as e:
        print(f"Contact email sending failed: {e}")

def contact(request):
    """Contact page view"""
    track_visitor(request, 'contact')
    
    if request.method == 'POST':
        form = ContactSubmissionForm(request.POST)
        if form.is_valid():
            contact = form.save()
            
            # Send email notifications
            send_contact_email(contact)
            
            # Render the same page with a success flag to trigger a popup
            visitor_stats = get_visitor_stats()
            context = {
                'form': ContactSubmissionForm(),
                'contact_success': True,
                'visitor_stats': visitor_stats,
            }
            return render(request, 'travels/contact.html', context)
    else:
        form = ContactSubmissionForm()
    
    visitor_stats = get_visitor_stats()
    context = {
        'form': form,
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/contact.html', context)

def send_booking_email(booking):
    """Send booking confirmation emails"""
    try:
        # Email to admin
        admin_subject = f'New Booking Request - {booking.name}'
        admin_message = f"""
        New booking request received:
        
        Customer Details:
        Name: {booking.name}
        Mobile: {booking.mobile}
        Email: {booking.email}
        
        Trip Details:
        Pickup Location: {booking.pickup_location}
        Destination: {booking.destination}
        Pickup Date: {booking.pickup_date}
        Pickup Time: {booking.pickup_time}
        Vehicle Type: {booking.vehicle_type}
        Passengers: {booking.passengers}
        No. of Days: {booking.number_of_days}
        
        Special Requests: {booking.special_requests}
        
        Booking ID: {booking.id}
        Submitted: {booking.created_at}
        """
        
        send_mail(
            admin_subject,
            admin_message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_FORM_RECIPIENT],
            fail_silently=False,
        )
        
        # Email to customer (if email provided)
        if booking.email:
            customer_subject = 'Booking Confirmation - Devi Travels'
            customer_message = f"""
            Dear {booking.name},
            
            Thank you for choosing Devi Travels! Your booking request has been received.
            
            Booking Details:
            Booking ID: {booking.id}
            Pickup: {booking.pickup_location}
            Destination: {booking.destination}
            Date & Time: {booking.pickup_date} at {booking.pickup_time}
            Vehicle: {booking.vehicle_type}
            Passengers: {booking.passengers}
            No. of Days: {booking.number_of_days}
            
            We will contact you within 30 minutes to confirm your booking.
            
            For immediate assistance, call: +91 98403 78161
            
            Best regards,
            Devi Travels Team
            """
            
            send_mail(
                customer_subject,
                customer_message,
                settings.DEFAULT_FROM_EMAIL,
                [booking.email],
                fail_silently=False,
            )
            
    except Exception as e:
        print(f"Email sending failed: {e}")

def book_now(request):
    """Quick booking modal/page"""
    track_visitor(request, 'book_now')
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            
            # Send email notifications
            send_booking_email(booking)
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Booking submitted successfully! Check your email for confirmation.'})
            else:
                messages.success(request, 'Your booking request has been submitted successfully! Check your email for confirmation.')
                return redirect('home')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = BookingForm()
    
    visitor_stats = get_visitor_stats()
    context = {
        'form': form,
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/book_now.html', context)

def counts(request):
    """Simple visitor counter page"""
    track_visitor(request, 'counts')
    
    visitor_stats = get_visitor_stats()
    
    context = {
        'visitor_stats': visitor_stats,
    }
    return render(request, 'travels/counts.html', context)

def api_visit(request):
    """Increment visit counter and return the new total as JSON.
    Intended to be called once per browser session from the client using sessionStorage.
    """
    try:
        total = VisitorCounter.increment_visits()
        return JsonResponse({
            'success': True,
            'total_visits': total,
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)
