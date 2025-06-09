from flask import Blueprint, render_template
from helpers import login_required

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
    return render_template("placeholder.html")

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
