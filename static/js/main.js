// Devi Travels - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // One-visit-per-browser-session: increment counter once via API using sessionStorage
    try {
        const sessionKey = 'devitours_visit_counted';
        if (!sessionStorage.getItem(sessionKey)) {
            const visitUrl = (window.location.origin || '') + '/api/visit/';
            fetch(visitUrl, { method: 'GET', credentials: 'same-origin' })
                .then(res => res.ok ? res.json() : Promise.reject(new Error('Visit API failed')))
                .then(data => {
                    if (data && data.success) {
                        sessionStorage.setItem(sessionKey, '1');
                        // Update any on-page counters if present
                        const counters = document.querySelectorAll('.counter-number[data-count]');
                        counters.forEach(el => {
                            const total = parseInt(data.total_visits, 10);
                            if (!isNaN(total)) {
                                el.setAttribute('data-count', total);
                                // Update visible text immediately
                                el.textContent = Number(total).toLocaleString();
                            }
                        });
                        console.log('[Visit] Count incremented. Total:', data.total_visits);
                    } else {
                        console.warn('[Visit] API responded without success flag', data);
                    }
                })
                .catch(err => console.warn('Visit increment error:', err));
        } else {
            // console.log('[Visit] Already counted this browser session.');
        }
    } catch (e) {
        console.warn('Session storage unavailable, skipping one-per-session visit logic.', e);
    }

    // (Removed) dynamic refresh from /api/total/ to match project state after counts page removal

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Navbar scroll effect
    window.addEventListener('scroll', function() {
        const navbar = document.querySelector('.navbar');
        if (window.scrollY > 50) {
            navbar.classList.add('navbar-scrolled');
        } else {
            navbar.classList.remove('navbar-scrolled');
        }
    });

    // Visitor Counter Animation
    function animateCounter(element, target, duration = 2000) {
        const start = 0;
        const increment = target / (duration / 16);
        let current = start;
        
        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                current = target;
                clearInterval(timer);
            }
            element.textContent = Math.floor(current).toLocaleString();
        }, 16);
    }

    // Initialize counter animation when section comes into view
    const counterSection = document.querySelector('.visitor-counter-section');
    if (counterSection) {
        const counterObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const counters = entry.target.querySelectorAll('.counter-number');
                    counters.forEach(counter => {
                        const target = parseInt(counter.getAttribute('data-count'));
                        if (target && !counter.classList.contains('animated')) {
                            counter.classList.add('animated');
                            animateCounter(counter, target);
                        }
                    });
                    counterObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });
        
        counterObserver.observe(counterSection);
    }

    // Form validation and submission
    const bookingForm = document.getElementById('bookingForm');
    if (bookingForm) {
        bookingForm.addEventListener('submit', function(e) {
            const submitBtn = this.querySelector('button[type="submit"]');
            const originalText = submitBtn.innerHTML;
            
            // Show loading state (Bootstrap spinner)
            submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>Submitting...';
            submitBtn.disabled = true;
            
            // Re-enable button after 3 seconds (in case of server delay)
            setTimeout(() => {
                submitBtn.innerHTML = originalText;
                submitBtn.disabled = false;
            }, 3000);
        });
    }

    // Phone number formatting
    const phoneInputs = document.querySelectorAll('input[type="tel"], input[name="mobile"]');
    phoneInputs.forEach(input => {
        input.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            if (value.length > 10) {
                value = value.substring(0, 10);
            }
            e.target.value = value;
        });
    });

    // Vehicle type change handler
    const vehicleSelect = document.querySelector('select[name="vehicle_type"]');
    const passengersInput = document.querySelector('input[name="passengers"]');
    
    if (vehicleSelect && passengersInput) {
        vehicleSelect.addEventListener('change', function() {
            const selectedValue = this.value;
            let maxPassengers = 4;
            
            switch(selectedValue) {
                case 'sedan':
                    maxPassengers = 4;
                    break;
                case 'suv':
                    maxPassengers = 7;
                    break;
                case 'luxury':
                    maxPassengers = 7;
                    break;
                case 'premium':
                    maxPassengers = 4;
                    break;
                case 'tempo':
                    maxPassengers = 17;
                    break;
                case 'bus':
                    maxPassengers = 52;
                    break;
            }
            
            passengersInput.setAttribute('max', maxPassengers);
            if (parseInt(passengersInput.value) > maxPassengers) {
                passengersInput.value = maxPassengers;
            }
        });
    }

    // Animate cards on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    // Observe all cards
    document.querySelectorAll('.service-card, .vehicle-card, .package-card, .testimonial-card, .feature-item, .value-card').forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'all 0.6s ease';
        observer.observe(card);
    });

    // WhatsApp floating button (optional)
    const whatsappBtn = document.createElement('div');
    whatsappBtn.innerHTML = `
        <a href="https://wa.me/919876543210" target="_blank" class="whatsapp-float">
            <i class="bi bi-whatsapp"></i>
        </a>
    `;
    whatsappBtn.querySelector('.whatsapp-float').style.cssText = `
        position: fixed;
        width: 60px;
        height: 60px;
        bottom: 20px;
        right: 20px;
        background-color: #25d366;
        color: white;
        border-radius: 50%;
        text-align: center;
        font-size: 24px;
        line-height: 60px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        z-index: 1000;
        transition: all 0.3s ease;
        text-decoration: none;
    `;
    
    whatsappBtn.querySelector('.whatsapp-float').addEventListener('mouseenter', function() {
        this.style.transform = 'scale(1.1)';
        this.style.boxShadow = '0 6px 20px rgba(0,0,0,0.25)';
    });
    
    whatsappBtn.querySelector('.whatsapp-float').addEventListener('mouseleave', function() {
        this.style.transform = 'scale(1)';
        this.style.boxShadow = '0 4px 12px rgba(0,0,0,0.15)';
    });
    
    document.body.appendChild(whatsappBtn);

    // Auto-hide alerts after 5 seconds (only those explicitly marked)
    // To auto-dismiss, add class 'auto-dismiss' or data-auto-dismiss="true" to the alert element.
    const alerts = document.querySelectorAll('.alert.auto-dismiss, .alert[data-auto-dismiss="true"]');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});

// Price calculator (basic)
function calculatePrice(vehicleType, hours, kilometers) {
    const rates = {
        'sedan': { perKm: 12, perHour: 200 },
        'suv': { perKm: 15, perHour: 300 },
        'luxury': { perKm: 20, perHour: 500 },
        'premium': { perKm: 35, perHour: 800 },
        'tempo': { perKm: 18, perHour: 400 },
        'bus': { perKm: 25, perHour: 600 }
    };
    
    const rate = rates[vehicleType] || rates['sedan'];
    const kmPrice = kilometers * rate.perKm;
    const hourPrice = hours * rate.perHour;
    
    return Math.max(kmPrice, hourPrice);
}

// Form validation helpers
function validatePhone(phone) {
    const phoneRegex = /^[6-9]\d{9}$/;
    return phoneRegex.test(phone);
}

function validateEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Show success message
function showSuccessMessage(message) {
    const alertDiv = document.createElement('div');
    alertDiv.className = 'alert alert-success alert-dismissible fade show';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alertDiv);
            bsAlert.close();
        }, 5000);
    }
}

// Vehicle Quote System
const vehicleData = {
    'dzire': {
        name: 'Maruti Dzire',
        image: '/static/img/dzire.png',
        description: 'Popular sedan with excellent comfort and fuel efficiency.',
        city5hrs: 1300,
        city10hrs: 2600,
        excessKm: 15,
        excessHour: 260,
        outstationKm: 15,
        driverBata: 600
    },
    'etios': {
        name: 'Toyota Etios',
        image: '/static/img/etios.png',
        description: 'Reliable and spacious sedan with Toyota\'s renowned quality.',
        city5hrs: 1300,
        city10hrs: 2600,
        excessKm: 15,
        excessHour: 260,
        outstationKm: 15,
        driverBata: 600
    },
    'innova': {
        name: 'Toyota Innova',
        image: '/static/img/innova.png',
        description: 'Most trusted MPV for family trips and group travel.',
        city5hrs: 1800,
        city10hrs: 3600,
        excessKm: 18,
        excessHour: 360,
        outstationKm: 18,
        driverBata: 600
    },
    'kia': {
        name: 'KIA Carens',
        image: '/static/img/KIA.png',
        description: 'Modern MPV with premium features and comfortable seating.',
        city5hrs: 1800,
        city10hrs: 3600,
        excessKm: 18,
        excessHour: 360,
        outstationKm: 18,
        driverBata: 600
    },
    'crysta': {
        name: 'Innova Crysta',
        image: '/static/img/crysta.png',
        description: 'Premium MPV with luxury features and superior comfort.',
        city5hrs: 2200,
        city10hrs: 4400,
        excessKm: 22,
        excessHour: 440,
        outstationKm: 22,
        driverBata: 600
    },
    'hycross': {
        name: 'Toyota HYcross',
        image: '/static/img/hycross.png',
        description: 'Latest hybrid luxury MPV with cutting-edge technology.',
        city5hrs: 2500,
        city10hrs: 5000,
        excessKm: 25,
        excessHour: 500,
        outstationKm: 25,
        driverBata: 600
    },
    'tempo12': {
        name: 'Tempo Traveller (12+1)',
        image: '/static/img/12-17-Seater.png',
        description: 'Comfortable group transportation with AC and reclining seats.',
        city5hrs: 2500,
        city10hrs: 5000,
        excessKm: 25,
        excessHour: 500,
        outstationKm: 25,
        driverBata: 800
    },
    'tempo17': {
        name: 'Tempo Traveller (17+1)',
        image: '/static/img/12-17-Seater.png',
        description: 'Large group transportation with premium comfort.',
        city5hrs: 3500,
        city10hrs: 7000,
        excessKm: 28,
        excessHour: 700,
        outstationKm: 28,
        driverBata: 900
    }
};

let currentVehicle = null;

function showVehicleQuote(vehicleType) {
    currentVehicle = vehicleType;
    const vehicle = vehicleData[vehicleType];
    
    if (!vehicle) {
        console.error('Vehicle data not found:', vehicleType);
        return;
    }
    
    // Update modal content
    document.getElementById('modalVehicleName').textContent = vehicle.name;
    document.getElementById('modalVehicleImage').src = vehicle.image;
    document.getElementById('modalVehicleDescription').textContent = vehicle.description;
    // Populate tariff details
    const elCity5 = document.getElementById('tariffCity5');
    const elCity10 = document.getElementById('tariffCity10');
    const elExcessKm = document.getElementById('tariffExcessKm');
    const elExcessHour = document.getElementById('tariffExcessHour');
    const elOutKm = document.getElementById('tariffOutstationKm');
    const elDriver = document.getElementById('tariffDriverWages');
    if (elCity5) elCity5.textContent = `₹${(vehicle.city5hrs || 0).toLocaleString()}`;
    if (elCity10) elCity10.textContent = `₹${(vehicle.city10hrs || 0).toLocaleString()}`;
    if (elExcessKm) elExcessKm.textContent = `₹${(vehicle.excessKm || 0).toLocaleString()}`;
    if (elExcessHour) elExcessHour.textContent = `₹${(vehicle.excessHour || 0).toLocaleString()}`;
    if (elOutKm) elOutKm.textContent = `₹${(vehicle.outstationKm || 0).toLocaleString()}`;
    if (elDriver) elDriver.textContent = `₹${(vehicle.driverBata || 0).toLocaleString()}`;
    // Populate quick summary cards
    const sCity5 = document.getElementById('summaryCity5');
    const sCity10 = document.getElementById('summaryCity10');
    const sOutKm = document.getElementById('summaryOutKm');
    const sDriver = document.getElementById('summaryDriver');
    const sExcessKm = document.getElementById('summaryExcessKm');
    const sExcessHour = document.getElementById('summaryExcessHour');
    if (sCity5) sCity5.textContent = `₹${(vehicle.city5hrs || 0).toLocaleString()}`;
    if (sCity10) sCity10.textContent = `₹${(vehicle.city10hrs || 0).toLocaleString()}`;
    if (sOutKm) sOutKm.textContent = `₹${(vehicle.outstationKm || 0).toLocaleString()}`;
    if (sDriver) sDriver.textContent = `₹${(vehicle.driverBata || 0).toLocaleString()}`;
    if (sExcessKm) sExcessKm.textContent = `₹${(vehicle.excessKm || 0).toLocaleString()}/km`;
    if (sExcessHour) sExcessHour.textContent = `₹${(vehicle.excessHour || 0).toLocaleString()}/hr`;
    
    // Show modal
    const modal = new bootstrap.Modal(document.getElementById('vehicleQuoteModal'));
    modal.show();
}

function calculateQuote() {
    if (!currentVehicle) return;
    
    const vehicle = vehicleData[currentVehicle];
    const tripType = document.getElementById('tripType').value;
    const duration = parseInt(document.getElementById('duration').value) || 0;
    const distance = parseInt(document.getElementById('distance').value) || 0;
    const days = parseInt(document.getElementById('days').value) || 1;
    const includeDriverBata = document.getElementById('includeDriverWages')?.checked;
    
    if (!tripType || duration <= 0 || distance <= 0) {
        alert('Please fill in all required fields');
        return;
    }
    
    let basePackage = 0;
    let excessDistance = 0;
    let excessHours = 0;
    let driverBata = 0;
    
    if (tripType === 'city') {
        // City usage calculation
        if (duration <= 5 && distance <= 50) {
            basePackage = vehicle.city5hrs;
        } else if (duration <= 10 && distance <= 100) {
            basePackage = vehicle.city10hrs;
        } else {
            // Use the higher package as base
            basePackage = vehicle.city10hrs;
            
            // Calculate excess
            if (distance > 100) {
                excessDistance = (distance - 100) * vehicle.excessKm;
            }
            if (duration > 10) {
                excessHours = Math.ceil((duration - 10) / 10) * vehicle.excessHour;
            }
        }
    } else {
        // Outstation usage calculation
        basePackage = distance * vehicle.outstationKm;
    }
    
    // Driver Bata calculation
    if (includeDriverBata) {
        driverBata = vehicle.driverBata * days;
    }
    
    // Calculate total
    const totalAmount = (basePackage + excessDistance + excessHours + driverBata) * days;
    
    // Update display
    document.getElementById('basePackage').textContent = `₹${basePackage.toLocaleString()}`;
    document.getElementById('excessDistance').textContent = `₹${excessDistance.toLocaleString()}`;
    document.getElementById('excessHours').textContent = `₹${excessHours.toLocaleString()}`;
    document.getElementById('driverBata').textContent = `₹${driverBata.toLocaleString()}`;
    document.getElementById('totalDays').textContent = days;
    document.getElementById('totalAmount').textContent = `₹${totalAmount.toLocaleString()}`;
    
    // Show results
    document.getElementById('quoteResults').style.display = 'block';
    
    // Scroll to results
    document.getElementById('quoteResults').scrollIntoView({ behavior: 'smooth' });
}

// Add click event listeners to vehicle cards
document.addEventListener('DOMContentLoaded', function() {
    // Add click handlers to vehicle cards
    document.querySelectorAll('.vehicle-card[data-vehicle]').forEach(card => {
        card.addEventListener('click', function(e) {
            // Don't trigger if clicking on the button
            if (e.target.closest('button')) return;
            
            const vehicleType = this.getAttribute('data-vehicle');
            showVehicleQuote(vehicleType);
        });
    });
    
    // Clean up any stray backdrops when the modal is hidden
    const quoteModalEl = document.getElementById('vehicleQuoteModal');
    if (quoteModalEl) {
        quoteModalEl.addEventListener('hidden.bs.modal', function () {
            document.querySelectorAll('.modal-backdrop').forEach(el => el.remove());
            document.body.classList.remove('modal-open');
            document.body.style.removeProperty('padding-right');
        });
    }
    // No quote form in redesigned modal
});
