import os
from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app
from helpers import allowed_file, apology, generate_time_slots, generate_googlecal_link
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db, Shoe, Vendor, Service, Booking
from datetime import datetime, date, timedelta

community_bp = Blueprint("community", __name__)

@community_bp.route("/community_feature")
@login_required
def community_feature():
    return render_template("placeholder.html")