import os
from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app
from helpers import allowed_file
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db

main_bp = Blueprint("main", __name__)

#for homepage 
@main_bp.route("/")
def homepage():
    return render_template("homepage.html")


#for shoe makeover [edited this 12,14,15 june]

#storing the service_vendors we support 
service_vendors = [
    {"id": 1, 
    "vendor": "the kind wash", 
    "bio": "Our mission is to promote a healthier, greener future in Singapore through specialized cleaning solutions. We focus on quality, care, and sustainability to minimize environmental impact while enhancing cleanliness and hygiene. Through efficient and eco-conscious services, we help individuals and families make responsible choices for themselves and the environment.", 
    "logo": "shoe service vendor/the kind wash logo.png",
    "sections": {
        "cleaning": {
            "title": "Cleaning Service Details",
            "details": [
                {"servicetype": "Sneakers/Sports shoes", "price": "$25"}, 
                {"servicetype": "Leather shoes (Leather wash)", "price": "$35"}, 
                {"servicetype": "Branded shoes (Special care)", "price": "$50"},
                {"servicetype": "Boots/Winter shoes (Boots care)", "price": "$50"},
            ] 
        },

        "design": {
            "title": "Design Service Details",
            "details": "Sorry! We currently do not offer service to design your own shoes"
        },

        "book service": {
            "title": "Book Service NOW",
            "details": "Choose service and book slot here" 
        }
    }
     },
    
    {"id": 2, 
    "vendor": "Artistra Studio", 
    "bio": "Artistra Studio is Singapore’s first art jamming studio specializing in guided Sneakers Art Jamming. Join us for a fun, therapeutic experience that lets you unleash your creativity while crafting wearable art!", 
    "logo": "shoe service vendor/Artistra Studio logo.jpg",
    "sections": {
        "cleaning": {
            "title": "Cleaning Service Details",
            "details": "Sorry! We currently do not offer service to clean your shoes"
        },

        "design": {
            "title": "Design Service Details",
            "details": [
                {"servicetype": "Bring Your Own Sneakers Package", "price": "$40 for 2 hours"}, 
                {"servicetype": "Bring Your Own Sneakers Package", "price": "$50 for 3 hours"}, 
            ] 
        },

        "book service": {
            "title": "Book Service NOW",
            "details": "Choose service and book slot here" 
        }
    }
     },

    
]


#showmakeover pg 
@main_bp.route("/shoe_makeover")
def shoe_makeover():
    return render_template("shoe_makeover.html", service_vendors=service_vendors)

#for the specific links within each vendor 
@main_bp.route("/vendor/<int:vendor_id>")
def vendor_info(vendor_id):
    vendor_info = None
    for v in service_vendors:
        if v["id"] == vendor_id:
            vendor_info =v
            break

    if vendor_info is None:
        return "Sorry, Error :("

    else:
        section = request.args.get("section", "cleaning") #default cleaning 
        service_name = request.args.get("service_name", "")
        return render_template("vendor_info.html", vendor_info=vendor_info, section=section, service_name=service_name)

#for the booking slot
@main_bp.route("/submit_booking", methods=["POST"])
def submit_booking():
    service_name = request.form["service_name"]
    date=request.form["date"]
    time=request.form["time"]
    vendor_id=request.form["vendor_id"]

    #need to store to database

    #submission successful 
    return render_template("thanku.html")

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
