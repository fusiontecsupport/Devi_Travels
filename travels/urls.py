from django.urls import path
from django.views.generic.base import RedirectView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('fleet/', views.fleet, name='fleet'),
    path('packages/', views.packages, name='packages'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('contact/', views.contact, name='contact'),
    path('book-now/', views.book_now, name='book_now'),
    # Redirect counts page to home - navbar counter still works
    path('counts/', RedirectView.as_view(url='/', permanent=False), name='counts'),
    path('api/visit/', views.api_visit, name='api_visit'),
]
