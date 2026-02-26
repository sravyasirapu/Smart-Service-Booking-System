from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Service, Booking
from .forms import UserRegisterForm 
# 1. Registration View
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST) # Change this
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('service_list')
    else:
        form = UserRegisterForm() # And change this
    return render(request, 'registration/register.html', {'form': form})
# 2. Service List View (Homepage)
def service_list(request):
    services = Service.objects.all() # Fetch all services from DB
    return render(request, 'bookings/service_list.html', {'services': services})

# 3. Booking Logic
@login_required
def book_service(request, service_id):
    service = Service.objects.get(id=service_id)
    # Create a booking record linked to the logged-in user
    Booking.objects.create(user=request.user, service=service)
    return redirect('my_bookings')

# 4. View My Bookings
@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})