import os
from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app, abort
from project.helpers import allowed_file, apology, generate_time_slots, generate_googlecal_link
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from project.models import db, Shoe, Vendor, Service, Booking, Post, Like, Comment
from datetime import datetime, date, timedelta

main_bp = Blueprint("main", __name__)

#Homepage route
@main_bp.route("/")
def homepage():
    return render_template("homepage.html")

#Profile Route 
@main_bp.route("/profile")
@login_required
def profile():
    user = current_user
    return render_template("profile.html", user=user)

#Edit Profile Route 
@main_bp.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    if request.method == "POST":
        current_user.email = request.form.get('email')
        current_user.bio = request.form.get('bio')

        file = request.files.get('profile_pic')

        if file and file.filename != "":
            if not allowed_file(file.filename):
                flash("Please upload an image file (png, jpg, jpeg, gif).", "danger")
                return redirect(url_for("main.edit_profile"))
            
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

##User shoe listing routes
@main_bp.route("/user_listings")
@login_required
def user_listings():
    shoes = db.session.query(Shoe).filter_by(user_id=current_user.id).all()
    return render_template("user_listings.html", shoes=shoes)

#Now appointments only show today or later
@main_bp.route("/my_appointments")
@login_required
def my_appointments():
    print(f"DEBUG: current_user.id = {current_user.id}")  

    #Is the day today and issit literally now
    today = date.today()
    now = datetime.now().time()

    user_bookings = db.session.query(Booking).filter(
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
    booking = db.session.get(Booking, booking_id)
    if not booking:
        abort(404)

    if booking.user_id != current_user.id:
        flash("You do not have permission to cancel this booking.", "danger")
        return redirect(url_for("main.my_appointments"))

    db.session.delete(booking)
    db.session.commit()

    return redirect(url_for('main.cancelled'))

#Cancel Booking Route 
@main_bp.route('/cancelled')
@login_required
def cancelled():
    return render_template('cancelled.html')

##Posts by users
@main_bp.route("/user_posts")
#Only GET method allowed
@login_required
def user_posts():
    posts = db.session.query(Post).filter_by(user_id=current_user.id).all()
    return render_template("user_posts.html", posts=posts)

