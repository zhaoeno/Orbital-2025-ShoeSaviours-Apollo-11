import os
from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app
from helpers import allowed_file, apology
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db, ShoeList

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
    query = ShoeList.query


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
