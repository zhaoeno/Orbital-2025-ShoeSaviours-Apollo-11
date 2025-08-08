from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from sqlalchemy import select, or_, and_, desc, asc
from project.models import Chat, Shoe, User, db
from project.helpers import apology, is_hate_speech

chat_bp = Blueprint("chat", __name__)

# create chat function
@chat_bp.route("/chat", methods=["GET", "POST"])
@login_required
def chat():
    # get the product and other user id from URL
    product_id = request.args.get("product_id", type=int)
    other_user_id = request.args.get("other_user_id", type=int)

    # if user sends a new message
    if request.method == "POST":
        message = request.form["message"]

        #If messaged flagged as inappropriate
        if is_hate_speech(message):
            return apology("We don't tolerate any hate!")
        
        new_message = Chat(
            product_id=product_id,
            sender_id=current_user.id,
            receiver_id=other_user_id,
            text=message,
        )

        db.session.add(new_message)
        db.session.commit()

        # redirect to same chat page to refresh and clear form
        return redirect(url_for("chat.chat", product_id=product_id, other_user_id=other_user_id))

    # to see past messages as well for listing
    messages = (
        db.session.query(Chat)
        .filter(
            Chat.product_id == product_id,
            or_(
                and_(Chat.sender_id == current_user.id, Chat.receiver_id == other_user_id),
                and_(Chat.sender_id == other_user_id, Chat.receiver_id == current_user.id),
            ),
        )
        .order_by(asc(Chat.timestamp))
        .all()
    )


    # get product and other user info to show in chat UI
    product = db.session.get(Shoe, product_id)
    other_user = db.session.get(User, other_user_id)

    return render_template("chat.html", product=product, other_user=other_user, messages=messages)


# my chat function
@chat_bp.route("/my_chats")
@login_required
def my_chats():
    # get all messages where current user is sender or receiver
    all_chats = (
        db.session.query(Chat)
        .filter(or_(Chat.sender_id == current_user.id, Chat.receiver_id == current_user.id))
        .order_by(desc(Chat.timestamp))
        .all()
    )

    # group chat by pdt and person chatting - create dictionary (key is pdt and other_user id, value is chat)
    convo = {}
    for chat in all_chats:
        other_user_id = chat.receiver_id if chat.sender_id == current_user.id else chat.sender_id
        key = (chat.product_id, other_user_id)

        # only keep most recent message per conversation
        if key not in convo:
            convo[key] = chat

    display_data = {}
    #Pass in the product and user for template to use
    for (product_id, user_id), last_sms in convo.items():
        product = db.session.get(Shoe, product_id)
        other_user = db.session.get(User, user_id)
        display_data[(product, other_user)] = last_sms

    return render_template("my_chats.html", display_data=display_data)

