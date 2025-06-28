from flask import Blueprint, render_template, request, current_app
from flask_login import login_required, current_user
from models import db, ShoeList, ShoeFilterHistory
from machinelearning.shoerecommendar import recommend_shoes
#from sklearn.ensemble import 


marketplace_bp = Blueprint("marketplace", __name__)

#create for shoe marketplace route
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

    # Save to filter history
    if any([price_filter, size, size_system, condition, shoe_type, audience]):
        db.session.add(ShoeFilterHistory(
            user_id=current_user.id,
            price=price_filter,
            size=float(size) if size else None,
            size_system=size_system,
            condition=condition,
            shoe_type=shoe_type,
            audience=audience
        ))
        db.session.commit()

    #Ensure current user's listings
    query = ShoeList.query.filter(ShoeList.user_id != current_user.id)

    if price_filter:
        if price_filter == 'Below 50':
            query = query.filter(ShoeList.price < 50)
        elif price_filter == 'Below 100':
            query = query.filter(ShoeList.price < 100)
        elif price_filter == 'Below 500':
            query = query.filter(ShoeList.price < 500)
        elif price_filter == 'Above 500':
            query = query.filter(ShoeList.price > 500)
 
    #Apply filters 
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







