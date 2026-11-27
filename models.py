from django.db import models
from bookings.models import Booking


class Payment(models.Model):

    PAYMENT_METHODS = [
        ('GCASH', 'GCash'),
        ('GOTYME', 'GoTyme'),
        ('ONLINE_BANKING', 'Online Banking'),
        ('OTHER', 'Other'),
    ]

    PAYMENT_STATUS = [
        ('PENDING', 'Pending'),
        ('VERIFIED', 'Verified'),
        ('FAILED', 'Failed'),
        ('REFUNDED', 'Refunded'),
    ]

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='payments'
    )

    payment_method = models.CharField(
        max_length=30,
        choices=PAYMENT_METHODS
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    reference_number = models.CharField(
        max_length=100,
        blank=True
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='PENDING'
    )

    payment_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Payment #{self.id} - {self.booking.event_name}"