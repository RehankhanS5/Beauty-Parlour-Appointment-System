from django.db import models

class Booking(models.Model):

    SERVICE_CHOICES = [
        ('Facial', 'Facial & Skin Care'),
        ('Hair Styling', 'Hair Styling'),
        ('Bridal Makeup', 'Bridal Makeup'),
        ('Manicure', 'Manicure & Pedicure'),
        ('Waxing', 'Waxing & Threading'),
        ('Body Spa', 'Body Spa'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    customer_name = models.CharField(max_length=100)

    mobile_number = models.CharField(max_length=15)

    email = models.EmailField()

    service = models.CharField(
        max_length=50,
        choices=SERVICE_CHOICES
    )

    booking_date = models.DateField()

    booking_time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name