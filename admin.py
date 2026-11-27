from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'booking',
        'payment_method',
        'amount',
        'payment_status',
        'payment_date',
    )

    list_filter = (
        'payment_method',
        'payment_status',
    )

    search_fields = (
        'reference_number',
        'booking__event_name',
    )