from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app
from helpers import allowed_file, apology
from flask_login import login_required, current_user
from datetime import datetime
from models import db, Chat, ShoeList, User
from sqlalchemy import or_, and_


chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/chat", methods=["GET","POST"])
@login_required


#create chat function
def chat():
    product_id = request.args.get("product_id")
    seller_id = request.args.get("seller_id")


    product_id=int(product_id)
    seller_id=int(seller_id)


    if request.method == "POST":
        message = request.form["message"]
        new_message = Chat(
            product_id = product_id,
            sender_id= current_user.id,
            receiver_id = seller_id,
            text=message,
        )


        db.session.add(new_message)
        db.session.commit()
        return redirect(url_for('chat.chat', product_id=product_id, seller_id=seller_id))


    # to see past messages as well for listing
    messages = Chat.query.filter(
        Chat.product_id==product_id,
        or_(
            and_(Chat.sender_id==current_user.id, Chat.receiver_id==seller_id),
            and_(Chat.sender_id==seller_id, Chat.receiver_id==current_user.id)
        )


    ).order_by(Chat.timestamp.asc()).all()


    product=ShoeList.query.get(product_id)
    seller = User.query.get(seller_id)


    return render_template("chat.html", product=product, seller=seller, messages=messages)




#my chat function
@chat_bp.route("/my_chats")
def my_chats():
    all_chats = Chat.query.filter(
        (Chat.sender_id == current_user.id) | (Chat.receiver_id == current_user.id)
    ).order_by(Chat.timestamp.desc()).all()


    #group chat by pdt and person chatting - create dictionary (key is pdt and other_user id, value is chat)
    convo = {}
    for chat in all_chats:
        other_user_id = chat.receiver_id if chat.sender_id == current_user.id else chat.sender_id
        key = (chat.product_id, other_user_id)


        if key not in convo:
            convo[key] = chat


    return render_template("my_chats.html", convo=convo)
       
