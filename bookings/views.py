from django.shortcuts import render, redirect, get_object_or_404
from .forms import BookingForm
from .models import Booking

def home(request):
    return render(request, 'home.html')

def book_appointment(request):

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            booking = form.save()

            return redirect(
                'booking_confirmation',
                booking_id=booking.id
            )

    else:

        service = request.GET.get('service', '')

        valid_services = [
            choice[0] for choice in Booking.SERVICE_CHOICES
        ]

        initial = {}

        if service in valid_services:
            initial['service'] = service

        form = BookingForm(initial=initial)

    return render(request, 'booking.html', {'form': form})

def booking_confirmation(request, booking_id):

    booking = get_object_or_404(Booking, id=booking_id)

    return render(
        request,
        'confirmation.html',
        {'booking': booking}
    )