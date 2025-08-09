from flask import Blueprint, request, redirect, url_for, render_template, abort
from project.helpers import generate_time_slots, generate_googlecal_link
from flask_login import login_required, current_user
from project.models import db, Shoe, Vendor, Service, Booking
from datetime import datetime, date, timedelta

service_bp = Blueprint("service", __name__)

# Shoe Makeover Page 
@service_bp.route("/shoe_makeover")
@login_required
def shoe_makeover():
    vendors = db.session.query(Vendor).all() 
    return render_template('shoe_makeover.html', vendors=vendors)

# For each vendor, there will be 2 service types, cleaning or design
# Based on what button person clicks, it will direct them to different pages 
# (One page for cleaning, another page for design)
@service_bp.route('/vendor/<int:vendor_id>')
@login_required
def vendor_info(vendor_id):
    section = request.args.get('section', 'cleaning')
    vendor = db.session.get(Vendor, vendor_id)
    if not vendor:
        abort(404)
    return render_template('vendor_info.html', vendor=vendor, section=section)

# Booking Route after 
@service_bp.route('/vendor/<int:vendor_id>/book-service', methods=['GET', 'POST'])
@login_required
def book_service(vendor_id):
    vendor = db.session.get(Vendor, vendor_id)
    if not vendor:
        abort(404)
    tomorrow = date.today() + timedelta(days=1)

    # Booking submission
    if request.method == 'POST':
        selected_date_str = request.form.get('date')
        service_name = request.form.get('service_name')
    # When page reload (user changes date selected on booking page)
    else:
        selected_date_str = request.args.get('date')
        service_name = request.args.get('service_name')

    # It forces users to only book dates from tomorrow onwards
    try:
        # If selected_date_str is None or invalid, fallback to tomorrow
        selected_date = datetime.strptime(selected_date_str, "%Y-%m-%d").date() if selected_date_str else tomorrow
    except (ValueError, TypeError):
        selected_date = tomorrow

    # Prevent past dates 
    if selected_date < tomorrow:
        selected_date = tomorrow

    # Generate the booking slots
    slot_duration = 60
    all_slots = generate_time_slots(vendor.open_time, vendor.close_time, slot_duration)

    existing_bookings = db.session.query(Booking).filter_by(vendor_id=vendor_id, booking_date=selected_date).all()
    booked_times = []
    for b in existing_bookings:
        start_time = b.booking_time
        end_time = (datetime.combine(selected_date, start_time) + timedelta(minutes=slot_duration)).time()
        booked_times.append((start_time, end_time))

    # Calculate available slots
    available_slots = []
    for start, end in all_slots:
        overlap = False
        for b_start, b_end in booked_times:
            if not (end <= b_start or start >= b_end):
                overlap = True
                break
        if not overlap:
            available_slots.append((start, end))

    # Handle Booking submission by POST 
    if request.method == 'POST':
        slot_time_str = request.form.get('slot_time')
        if not slot_time_str or not service_name:
            return render_template('book_service.html',
                                   vendor=vendor,
                                   available_slots=available_slots,
                                   selected_date=selected_date,
                                   service_name=service_name,
                                   tomorrow_str=tomorrow.isoformat(),
                                   error="Please select both a service and time slot.")

        slot_time = datetime.strptime(slot_time_str, "%H:%M").time()
        req_end = (datetime.combine(selected_date, slot_time) + timedelta(minutes=slot_duration)).time()

        for b_start, b_end in booked_times:
            if not (req_end <= b_start or slot_time >= b_end):
                return render_template('book_service.html',
                                       vendor=vendor,
                                       available_slots=available_slots,
                                       selected_date=selected_date,
                                       service_name=service_name,
                                       tomorrow_str=tomorrow.isoformat(),
                                       error="That slot was just taken. Please pick another.")

        service = db.session.query(Service).filter_by(vendor_id=vendor_id, service_name=service_name).first()
        if not service:
            return render_template('book_service.html',
                                   vendor=vendor,
                                   available_slots=available_slots,
                                   selected_date=selected_date,
                                   service_name=service_name,
                                   tomorrow_str=tomorrow.isoformat(),
                                   error="Selected service not found.")

        # Create new booking
        booking = Booking(
            vendor_id=vendor_id,
            service_id=service.id,
            booking_date=selected_date,
            booking_time=slot_time,
            user_id=current_user.id
        )
        db.session.add(booking)
        db.session.commit()

        # Generate Google Calendar Link 
        gcal_link = generate_googlecal_link(
            booking_date=selected_date,
            booking_time=slot_time,
            vendor_name=vendor.name,
            vendor_email=vendor.email,
            vendor_address=vendor.address,
            service_name=service_name
        )

        # Thank you page after booking 
        return render_template(
            'thankyou.html',
            vendor=vendor,
            selected_date=selected_date,
            slot_time=slot_time,
            service_name=service_name,
            gcal_link=gcal_link
        )

    # Initial Booking page load 
    return render_template(
        'book_service.html',
        vendor=vendor,
        available_slots=available_slots,
        selected_date=selected_date,
        service_name=service_name,
        tomorrow_str=tomorrow.isoformat()
    )

