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

#Upload shoes 
@main_bp.route("/upload_shoe", methods=["GET", "POST"])
@login_required
def upload_shoe():
    #POST request
    if request.method == "POST":
        name = request.form.get("name")
        brand = request.form.get("brand")
        price = request.form.get("price")
        size = request.form.get("size")
        size_system = request.form.get("size_system")
        condition = request.form.get("condition")
        shoe_type = request.form.get("shoe_type")
        audience = request.form.get("audience")
        file = request.files.get("image")

        # Validate inputs 
        if not all([name, brand, price, size, size_system, condition, shoe_type, audience]):
            flash("Please fill all fields.", "danger")
            return redirect(url_for("main.upload_shoe"))

        if not file or file.filename == "":
            flash("Please upload an image.", "danger")
            return redirect(url_for("main.upload_shoe"))
        
        if not allowed_file(file.filename):
            flash("File type not allowed. Please upload an image file (png, jpg, jpeg, gif).", "danger")
            return redirect(url_for("main.upload_shoe"))

        filename = secure_filename(file.filename)
        save_path = os.path.join("static/shoe_uploads", filename)

        try:
            file.save(save_path)
        except Exception as e:
            return apology("Failed to Save...")

        # Save to database
        new_shoe = ShoeList(
            name=name,
            brand=brand,
            price=price,
            size=float(size),
            size_system=size_system,
            condition=condition,
            shoe_type=shoe_type,
            audience=audience,
            image_filename=filename,
            user_id=current_user.id
        )
        db.session.add(new_shoe)
        db.session.commit()

        flash("Shoe listed successfully!", "success")
        return redirect(url_for("main.shoe_marketplace"))

    #Get request
    return render_template("upload_shoe.html")


@main_bp.route("/edit_listings/<int:shoe_id>", methods=["GET", "POST"])
@login_required
def edit_listings(shoe_id):
    shoe = ShoeList.query.get_or_404(shoe_id)

    #Check if user have access
    if shoe.user_id != current_user.id:
        return apology("You are not authorized to edit this listing.", "danger")

    #Edit listing by POST
    if request.method == "POST":
        shoe.name = request.form.get("name")
        shoe.brand = request.form.get("brand")
        shoe.price = float(request.form.get("price"))
        shoe.size = float(request.form.get("size"))    
        shoe.size_system = request.form.get("size_system")
        shoe.condition = request.form.get("condition")
        shoe.shoe_type = request.form.get("shoe_type")
        shoe.audience = request.form.get("audience")

        file = request.files.get("image")

        if file and file.filename != "":
            if not allowed_file(file.filename):
                flash("Please upload an image file (png, jpg, jpeg, gif).", "danger")
                return redirect(url_for("main.edit_listings", shoe_id=shoe_id))

            filename = secure_filename(file.filename)
            upload_folder = os.path.join(current_app.root_path, 'static/shoe_uploads')
            os.makedirs(upload_folder, exist_ok=True)
            file.save(os.path.join(upload_folder, filename))
            shoe.image_filename = filename

        db.session.commit()
        flash("Listing updated successfully!", "success")
        return redirect(url_for("main.user_listings"))

    # If GET
    return render_template("edit_listings.html", shoe=shoe)


@main_bp.route("/delete_listings/<int:shoe_id>", methods=["POST"])
@login_required
def delete_listings(shoe_id):
    shoe = ShoeList.query.get_or_404(shoe_id)

    # Ensure only the owner can delete
    if shoe.user_id != current_user.id:
        flash("Unauthorized access", "danger")
        return redirect(url_for("main.user_listings"))

    db.session.delete(shoe)
    db.session.commit()
    flash("Listing deleted successfully", "success")
    return redirect(url_for("main.user_listings"))


#create for shoe marketplace route
@main_bp.route("/shoe_marketplace")
@login_required
def shoe_marketplace():
    # Get filters from query string
    price_filter = request.args.get('price')
    size = request.args.get('size')
    size_system = request.args.get('size_system')
    condition = request.args.get('condition')
    shoe_type = request.args.get('shoe_type')
    audience = request.args.get('audience')

    #Ensure all listing except users' own listing 
    query = ShoeList.query.filter(ShoeList.user_id != current_user.id)

    if price_filter:
        if price_filter == 'Below 50':
            query = query.filter(ShoeList.price < 50)
        elif price_filter == 'Below 100':
            query = query.filter(ShoeList.price < 100)
        elif price_filter == 'Below 500':
            query = query.filter(ShoeList.price < 500)
        elif price_filter == 'Above 700':
            query = query.filter(ShoeList.price > 700)

    if size:
        query = query.filter(ShoeList.size == float(size))

    if size_system:
        query = query.filter(ShoeList.size_system == size_system)

    if condition:
        query = query.filter(ShoeList.condition == condition)

    if shoe_type:
        query = query.filter(ShoeList.shoe_type == shoe_type)

    if audience:
        query = query.filter(ShoeList.audience == audience)

    shoes = query.all()

    return render_template("shoe_marketplace.html", shoes=shoes, filters=request.args)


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

    #Get sleetced date and service name depending on method (POST or GET)
    if request.method == 'POST':
        selected_date_str = request.form.get('date')
        service_name = request.form.get('service_name')
    else:
        selected_date_str = request.args.get('date')
        service_name = request.args.get('service_name')

    #Convert the string to date (default today)
    try:
        selected_date = datetime.strptime(selected_date_str, "%Y-%m-%d").date() if selected_date_str else date.today()
    except ValueError:
        selected_date = date.today()

    #Calculating slots ... 
    slot_duration = 60
    all_slots = generate_time_slots(vendor.open_time, vendor.close_time, slot_duration)

    existing_bookings = Booking.query.filter_by(vendor_id=vendor_id, booking_date=selected_date).all()
    booked_times = []
    for b in existing_bookings:
        start_time = b.booking_time
        end_time = (datetime.combine(selected_date, start_time) + timedelta(minutes=slot_duration)).time()
        booked_times.append((start_time, end_time))

    #Filter available slots 
    available_slots = []
    for start, end in all_slots:
        overlap = False
        for b_start, b_end in booked_times:
            if not (end <= b_start or start >= b_end):
                overlap = True
                break
        if not overlap:
            available_slots.append((start, end))

    #Handle Booking  
    if request.method == 'POST':
        slot_time_str = request.form.get('slot_time')
        if not slot_time_str or not service_name:
            flash("Please select both a service and time slot.", "danger")
            return redirect(request.url)

        slot_time = datetime.strptime(slot_time_str, "%H:%M").time()

        for b_start, b_end in booked_times:
            req_end = (datetime.combine(selected_date, slot_time) + timedelta(minutes=slot_duration)).time()
            if not (req_end <= b_start or slot_time >= b_end):
                flash("That slot was just taken. Please pick another.", "danger")
                return redirect(request.url)

        #Create and safe booking 
        booking = Booking(
            vendor_id=vendor_id,
            service_id=Service.query.filter_by(vendor_id=vendor_id, service_name=service_name).first().id,
            booking_date=selected_date,
            booking_time=slot_time,
            user_id=current_user.id
        )
        db.session.add(booking)
        db.session.commit()

        # Generate Google Calendar link
        gcal_link = generate_googlecal_link(
            booking_date=selected_date,
            booking_time=slot_time,
            vendor_name=vendor.name,
            service_name=service_name
    )

        flash(f"Booking confirmed! <a href='{gcal_link}' target='_blank'>Add to Google Calendar</a>", "success")
        return redirect(url_for('main.vendor_info', vendor_id=vendor_id))

    today_str = date.today().isoformat()

    #GET render booking template after failed POST for booking 
    return render_template(
        'book_service.html',
        vendor=vendor,
        available_slots=available_slots,
        selected_date=selected_date,
        service_name=service_name,
        today_str=today_str
    )

@main_bp.route("/my_appointments")
@login_required
#Okk i planning to filter if the day pass already or appoitnment over and ensure no one can book appt 
def my_appointments():
    print(f"DEBUG: current_user.id = {current_user.id}")  # Debug print to verify 

    user_bookings = Booking.query.filter_by(user_id=current_user.id).order_by(
        Booking.booking_date, Booking.booking_time
    ).all()

    print(f"DEBUG: Found {len(user_bookings)} bookings for user {current_user.id}")

    return render_template("my_appointments.html", bookings=user_bookings)