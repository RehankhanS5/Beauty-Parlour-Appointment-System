from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'customer_name',
        'mobile_number',
        'email',
        'service',
        'booking_date',
        'booking_time',
        'status',
    )

    list_filter = (
        'service',
        'status',
        'booking_date',
    )

    search_fields = (
        'customer_name',
        'mobile_number',
        'email',
    )

    list_editable = ('status',)

    ordering = ('-created_at',)