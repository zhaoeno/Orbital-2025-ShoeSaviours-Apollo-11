import os
from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app
from helpers import allowed_file, apology, generate_time_slots, generate_googlecal_link
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db, ShoeList, Vendor, Service, Booking
from datetime import datetime, date, timedelta

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def homepage():
    return render_template("homepage.html")

@main_bp.route("/profile")
@login_required
def profile():
    user = current_user
    return render_template("profile.html", user=user)

@main_bp.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    if request.method == "POST":
        current_user.email = request.form.get('email')
        current_user.bio = request.form.get('bio')

        file = request.files.get('profile_pic')
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            upload_folder = current_app.config.get('UPLOAD_FOLDER', 'static/profile_pics')
            filepath = os.path.join(upload_folder, filename)
            file.save(filepath)
            current_user.profile_pic = filename

        db.session.commit()
        flash("Profile updated successfully!")
        return redirect(url_for("main.profile"))

    return render_template("edit_profile.html")

##Shoe listing for users
@main_bp.route("/user_listings")
#Only GET method allowed
@login_required
def user_listings():
    shoes = ShoeList.query.filter_by(user_id=current_user.id).all()
    return render_template("user_listings.html", shoes=shoes)

@main_bp.route("/community_feature")
@login_required
def community_feature():
    return render_template("placeholder.html")

##Functions for shoemakeover
@main_bp.route("/shoe_makeover")
@login_required
def shoe_makeover():
    vendors = Vendor.query.all()
    return render_template('shoe_makeover.html', vendors=vendors)

#Cleaning services for each vendor page
@main_bp.route('/vendor/<int:vendor_id>')
@login_required
def vendor_info(vendor_id):
    section = request.args.get('section', 'cleaning')
    vendor = Vendor.query.get_or_404(vendor_id)
    return render_template('vendor_info.html', vendor=vendor, section=section)


#Booking Route after 
@main_bp.route('/vendor/<int:vendor_id>/book-service', methods=['GET', 'POST'])
@login_required
def book_service(vendor_id):
    vendor = Vendor.query.get_or_404(vendor_id)
    tomorrow = date.today() + timedelta(days=1)

    if request.method == 'POST':
        selected_date_str = request.form.get('date')
        service_name = request.form.get('service_name')
    else:
        selected_date_str = request.args.get('date')
        service_name = request.args.get('service_name')

    #Make it into date object 
    try:
        selected_date = datetime.strptime(selected_date_str, "%Y-%m-%d").date() if selected_date_str else date.today()
    except ValueError:
        selected_date = tomorrow

    #Prevent past dates 
    if selected_date < tomorrow:
        selected_date = tomorrow

    #Generate the booking slots
    slot_duration = 60
    all_slots = generate_time_slots(vendor.open_time, vendor.close_time, slot_duration)

    existing_bookings = Booking.query.filter_by(vendor_id=vendor_id, booking_date=selected_date).all()
    booked_times = []
    for b in existing_bookings:
        start_time = b.booking_time
        end_time = (datetime.combine(selected_date, start_time) + timedelta(minutes=slot_duration)).time()
        booked_times.append((start_time, end_time))

    available_slots = []
    for start, end in all_slots:
        overlap = False
        for b_start, b_end in booked_times:
            if not (end <= b_start or start >= b_end):
                overlap = True
                break
        if not overlap:
            available_slots.append((start, end))

    if request.method == 'POST':
        slot_time_str = request.form.get('slot_time')
        if not slot_time_str or not service_name:
            return render_template('book_service.html',
                                   vendor=vendor,
                                   available_slots=available_slots,
                                   selected_date=selected_date,
                                   service_name=service_name,
                                   today_str=date.today().isoformat(),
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
                                       today_str=date.today().isoformat(),
                                       error="That slot was just taken. Please pick another.")

        booking = Booking(
            vendor_id=vendor_id,
            service_id=Service.query.filter_by(vendor_id=vendor_id, service_name=service_name).first().id,
            booking_date=selected_date,
            booking_time=slot_time,
            user_id=current_user.id
        )
        db.session.add(booking)
        db.session.commit()

        gcal_link = generate_googlecal_link(
            booking_date=selected_date,
            booking_time=slot_time,
            vendor_name=vendor.name,
            vendor_email=vendor.email,
            vendor_address=vendor.address,
            service_name=service_name
        )

        return render_template(
            'thankyou.html',
            vendor=vendor,
            selected_date=selected_date,
            slot_time=slot_time,
            service_name=service_name,
            gcal_link=gcal_link
        )

    return render_template(
        'book_service.html',
        vendor=vendor,
        available_slots=available_slots,
        selected_date=selected_date,
        service_name=service_name,
        tomorrow_str= tomorrow.isoformat()
    )


#Now appointments only show today or later
@main_bp.route("/my_appointments")
@login_required
def my_appointments():
    print(f"DEBUG: current_user.id = {current_user.id}")  

    #Is the day today and issit literally now
    today = date.today()
    now = datetime.now().time()

    user_bookings = Booking.query.filter(
        Booking.user_id == current_user.id,
        ((Booking.booking_date > today) | 
        ((Booking.booking_date == today) & (Booking.booking_time >= now)))
    ).order_by(
        Booking.booking_date, Booking.booking_time
    ).all()

    bookings = []
    for booking in user_bookings:
        gcal_link = generate_googlecal_link(
            booking_date=booking.booking_date,
            booking_time=booking.booking_time,
            vendor_name=booking.vendor.name,
            vendor_email=booking.vendor.email,
            vendor_address=booking.vendor.address,
            service_name=booking.service.service_name
        )
        bookings.append((booking, gcal_link))

    return render_template("my_appointments.html", bookings=bookings)

@main_bp.route('/cancel-booking/<int:booking_id>', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)

    if booking.user_id != current_user.id:
        flash("You do not have permission to cancel this booking.", "danger")
        return redirect(url_for("main.my_appointments"))

    db.session.delete(booking)
    db.session.commit()

    return redirect(url_for('main.cancelled'))


@main_bp.route('/cancelled')
@login_required
def cancelled():
    return render_template('cancelled.html')

        

