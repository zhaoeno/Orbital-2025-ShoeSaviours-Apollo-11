from flask import Blueprint, render_template
from helpers import login_required

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def homepage():
    return render_template("homepage.html")

@main_bp.route("/shoe_marketplace")
@login_required
def shoemarketplace():
    return render_template("placeholder.html")

@main_bp.route("/shoe_makeover")
@login_required
def shoemakeover():
    return render_template("placeholder.html")

@main_bp.route("/profile")
@login_required
def profile():
    return render_template("placeholder.html")

@main_bp.route("/community_feature")
@login_required
def community_feature():
    return render_template("placeholder.html")
