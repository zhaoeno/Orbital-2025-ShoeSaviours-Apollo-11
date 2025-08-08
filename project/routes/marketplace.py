from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from project.models import db, Shoe, ShoeFilterHistory
from project.machinelearning.shoerecommendar import recommend_shoes
# from sklearn.ensemble import 

marketplace_bp = Blueprint("marketplace", __name__)

# create for shoe marketplace route
@marketplace_bp.route("/shoe_marketplace")
@login_required
def shoe_marketplace():
    # Get filters from query string
    price_filter = request.args.get('price')
    size = request.args.get('size')
    size_system = request.args.get('size_system')
    condition = request.args.get('condition')
    shoe_type = request.args.get('shoe_type')
    audience = request.args.get('audience')

    # Ensure current user's listings
    query = db.session.query(Shoe).filter(Shoe.user_id != current_user.id)

    if price_filter:
        if price_filter == 'Below 50':
            query = query.filter(Shoe.price < 50)
        elif price_filter == 'Below 100':
            query = query.filter(Shoe.price < 100)
        elif price_filter == 'Below 500':
            query = query.filter(Shoe.price < 500)
        elif price_filter == 'Above 500':
            query = query.filter(Shoe.price > 500)
 
    # Apply filters 
    if size:
        query = query.filter(Shoe.size == float(size))

    if size_system:
        query = query.filter(Shoe.size_system == size_system)

    if condition:
        query = query.filter(Shoe.condition == condition)

    if shoe_type:
        query = query.filter(Shoe.shoe_type == shoe_type)

    if audience:
        query = query.filter(Shoe.audience == audience)

    shoes = query.all()

    # Fetch and encode user filter history
    raw_history = ShoeFilterHistory.query.filter_by(user_id=current_user.id).order_by(ShoeFilterHistory.timestamp.desc()).limit(20).all()
    history_dicts = []
    for h in raw_history:
        history_dicts.append({
            "price": h.price,
            "size": h.size,
            "size_system": h.size_system,
            "condition": h.condition,
            "shoe_type": h.shoe_type,
            "audience": h.audience
        })
    
    recommended = recommend_shoes(shoes, history_dicts)
    return render_template("shoe_marketplace.html", shoes=recommended, filters=request.args)


# New POST route to save filter history
@marketplace_bp.route("/save_filter_history", methods=["POST"])
@login_required
def save_filter_history():
    data = request.get_json()

    price = data.get("price")
    size = data.get("size")
    size_system = data.get("size_system")
    condition = data.get("condition")
    shoe_type = data.get("shoe_type")
    audience = data.get("audience")

    db.session.add(ShoeFilterHistory(
        user_id=current_user.id,
        price=price,
        size=float(size) if size else None,
        size_system=size_system,
        condition=condition,
        shoe_type=shoe_type,
        audience=audience
    ))
    db.session.commit()

    return jsonify({"status": "success"}), 200







