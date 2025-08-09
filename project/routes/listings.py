from project.helpers import allowed_file, apology
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, abort
from flask_login import login_required, current_user
from project.models import db, Shoe, Chat
from werkzeug.utils import secure_filename
import os

listings_bp = Blueprint("listings", __name__)

#Upload shoes 
@listings_bp.route("/upload_shoe", methods=["GET", "POST"])
@login_required
def upload_shoe():
    #POST request for users to upload shoes 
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
            return redirect(url_for("listings.upload_shoe"))

        if not file or file.filename == "":
            flash("Please upload an image.", "danger")
            return redirect(url_for("listings.upload_shoe"))
        
        if not allowed_file(file.filename):
            flash("File type not allowed. Please upload an image file (png, jpg, jpeg, gif).", "danger")
            return redirect(url_for("listings.upload_shoe"))

        filename = secure_filename(file.filename)
        save_dir = os.path.join(current_app.root_path, "static", "shoe_uploads")
        os.makedirs(save_dir, exist_ok=True)
        save_path = os.path.join(save_dir, filename)

        try:
            file.save(save_path)
        except Exception as e:
            return apology("Failed to Save...")

        #Save to database
        new_shoe = Shoe(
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
        return redirect(url_for("marketplace.shoe_marketplace"))

    #Get request for users to access this route
    return render_template("upload_shoe.html")


#Edit Listings
@listings_bp.route("/edit_listings/<int:shoe_id>", methods=["GET", "POST"])
@login_required
def edit_listings(shoe_id):
    shoe = db.session.get(Shoe, shoe_id)
    if not shoe:
        abort(404)

    #Check if only user can edit their own shoe listing
    if shoe.user_id != current_user.id:
        return apology("You are not authorized to edit this listing.", "danger")

    #Edit listing by POST request 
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

    # Else, GET request to access this route
    return render_template("edit_listings.html", shoe=shoe)


#Delete listing route
@listings_bp.route("/delete_listings/<int:shoe_id>", methods=["POST"])
@login_required
def delete_listings(shoe_id):
    shoe = db.session.get(Shoe, shoe_id)
    if not shoe:
        abort(404)

    if shoe.user_id != current_user.id:
        flash("Unauthorized access", "danger")
        return redirect(url_for("main.user_listings"))

    try:
        # Delete all chats linked to this shoe first
        db.session.execute(db.delete(Chat).where(Chat.product_id == shoe.id))
        db.session.delete(shoe)
        db.session.commit()
        flash("Listing deleted successfully", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Error deleting listing: {str(e)}", "danger")
    
    return redirect(url_for("main.user_listings"))





