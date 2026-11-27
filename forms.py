
from django import forms
from django.utils import timezone

from .models import Booking, DessertPackage


class PackageSelect(forms.Select):
    """
    Adds the actual package price to each dropdown option
    so the booking page can calculate payments using JavaScript.
    """

    def create_option(
        self,
        name,
        value,
        label,
        selected,
        index,
        subindex=None,
        attrs=None
    ):
        option = super().create_option(
            name,
            value,
            label,
            selected,
            index,
            subindex=subindex,
            attrs=attrs
        )

        package = getattr(value, 'instance', None)

        if package:
            option['attrs']['data-price'] = str(package.price)

        return option


class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking

        fields = [
            'customer_name',
            'customer_email',
            'customer_phone',
            'package',
            'event_name',
            'event_date',
            'event_time',
            'venue_address',
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name',
            }),

            'customer_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address',
            }),

            'customer_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: 09XXXXXXXXX',
            }),

            'package': PackageSelect(attrs={
                'class': 'form-control',
            }),

            'event_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: Birthday Celebration',
            }),

            'event_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
            }),

            'event_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control',
            }),

            'venue_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter your complete event venue address',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['package'].queryset = (
            DessertPackage.objects.filter(
                is_available=True
            ).order_by('price')
        )

        self.fields['package'].empty_label = 'Select a dessert package'

        # Customer contact details are required for every reservation.
        self.fields['customer_name'].required = True
        self.fields['customer_email'].required = True
        self.fields['customer_phone'].required = True

    def clean(self):
        cleaned_data = super().clean()

        event_date = cleaned_data.get('event_date')

        if event_date:

            if event_date < timezone.localdate():

                self.add_error(
                    'event_date',
                    'You cannot book a date in the past.'
                )

            elif event_date.weekday() == 6:

                self.add_error(
                    'event_date',
                    'Bookings are not allowed on Sundays.'
                )

            else:

                active_bookings = Booking.objects.filter(
                    event_date=event_date,
                    booking_status__in=['PENDING', 'CONFIRMED']
                )

                if self.instance and self.instance.pk:
                    active_bookings = active_bookings.exclude(
                        pk=self.instance.pk
                    )

                if active_bookings.count() >= 2:

                    self.add_error(
                        'event_date',
                        'Sorry! This date is already fully booked.'
                    )

        return cleaned_data
