
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.utils.html import escape


def send_customer_email(subject, booking, message, heading):

    customer_email = booking.customer.email

    if not customer_email:
        print(
            f"Email not sent: {booking.customer.username} "
            "has no registered email address."
        )
        return False

    customer_name = escape(
        booking.customer.get_full_name()
        or booking.customer.username
    )

    event_name = escape(booking.event_name)
    heading = escape(heading)
    message = escape(message)

    package_name = (
        escape(booking.package.package_name)
        if booking.package else "No package selected"
    )

    event_date = booking.event_date.strftime("%B %d, %Y")
    event_time = booking.event_time.strftime("%I:%M %p")

    plain_message = (
        f"Hello {customer_name},\n\n"
        f"{message}\n\n"
        f"Booking Reference: #{booking.id}\n"
        f"Event: {booking.event_name}\n"
        f"Dessert Package: {booking.package.package_name if booking.package else 'No package selected'}\n"
        f"Event Date: {event_date}\n"
        f"Event Time: {event_time}\n\n"
        "Thank you for choosing 4C'S Dessert Buffet!"
    )

    html_message = f"""
    <!DOCTYPE html>
    <html>
    <body style="margin:0;padding:25px;background:#fff5f5;
                 font-family:Arial,sans-serif;color:#51434a;">

        <div style="max-width:600px;margin:auto;background:white;
                    border-radius:15px;padding:30px;
                    border:1px solid #f0dce3;">

            <h1 style="text-align:center;color:#bd718c;">
                4C'S Dessert Buffet
            </h1>

            <h2 style="color:#ad617e;text-align:center;">
                {heading}
            </h2>

            <p>Hello <strong>{customer_name}</strong>,</p>

            <p>{message}</p>

            <div style="background:#fff0f5;padding:20px;
                        border-radius:10px;margin-top:20px;">

                <h3 style="color:#ad617e;">
                    Reservation Details
                </h3>

                <p><strong>Booking Reference:</strong> #{booking.id}</p>
                <p><strong>Event:</strong> {event_name}</p>
                <p><strong>Dessert Package:</strong> {package_name}</p>
                <p><strong>Event Date:</strong> {event_date}</p>
                <p><strong>Event Time:</strong> {event_time}</p>

            </div>

            <p>Thank you for choosing 4C'S Dessert Buffet!</p>

        </div>

    </body>
    </html>
    """

    try:
        email = EmailMultiAlternatives(
            subject=subject,
            body=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[customer_email],
        )

        email.attach_alternative(
            html_message,
            "text/html"
        )

        email.send(fail_silently=False)

        print(f"Email successfully sent to {customer_email}")
        return True

    except Exception as error:
        print(f"Email sending failed: {error}")
        return False


def send_booking_submitted_email(booking):

    return send_customer_email(
        subject="Reservation Received - 4C'S Dessert Buffet",
        booking=booking,
        heading="Reservation Received!",
        message=(
            "We have received your dessert buffet reservation. "
            "Our team will review your booking and notify you "
            "once its status has been updated."
        ),
    )


def send_booking_approved_email(booking):

    return send_customer_email(
        subject="Reservation Confirmed - 4C'S Dessert Buffet",
        booking=booking,
        heading="Your Reservation is Confirmed!",
        message=(
            "Good news! Your dessert buffet reservation has "
            "been approved. Thank you for choosing our service."
        ),
    )


def send_booking_rejected_email(booking):

    return send_customer_email(
        subject="Reservation Update - 4C'S Dessert Buffet",
        booking=booking,
        heading="Reservation Update",
        message=(
            "We regret to inform you that your reservation "
            "could not be approved. Please contact our team "
            "if you need further assistance."
        ),
    )
