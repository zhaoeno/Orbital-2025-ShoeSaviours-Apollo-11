import os
from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app
from helpers import allowed_file
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def homepage():
    return render_template("homepage.html")

@main_bp.route("/shoe_makeover")
@login_required
def shoe_makeover():
    return render_template("placeholder.html")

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



@main_bp.route("/community_feature")
@login_required
def community_feature():
    return render_template("placeholder.html")


#create for shoe marketplace route
@main_bp.route("/shoe_marketplace")
#will have to subsequently implement how to allow ppl to post their listings here 
def shoe_marketplace():
    shoes = [
        {"type": "Sneakers", "price": 100, "image": "sneakers.jpg"},
        {"type": "Professional", "price": 500, "image": "professional.jpg"},
        {"type": "Sandals", "price": 50, "image": "sandals.jpeg"}
    ]
    return render_template("shoe_marketplace.html", shoes=shoes)
