import pytest
from project.models import Chat, User, Shoe
from datetime import datetime
from pytz import timezone

def test_create_chat(session, app):
    with app.app_context():
        # Create users
        sender = User(username="buyer", email="buyer@test.com", password_hash="test")
        receiver = User(username="seller", email="seller@test.com", password_hash="test")
        session.add_all([sender, receiver])
        session.commit()  

        # Create a shoe listing owned by receiver
        shoe = Shoe(
            name="Bata Shoes",
            brand="Bata",
            price=100,
            size=10,
            size_system="US",
            condition="New",
            shoe_type="Professional",
            audience="Men",
            image_filename="bata.jpg",
            user_id=receiver.id
        )
        session.add(shoe)
        session.commit()  

        chat = Chat(
            product_id=shoe.id,
            sender_id=sender.id,
            receiver_id=receiver.id,
            text="<>Testing chat creation!?*",
            timestamp=datetime.now(timezone("Asia/Singapore"))
        )
        session.add(chat)
        session.commit()

        chat_record = session.query(Chat).first()
        assert chat_record.product_id == shoe.id
        assert chat_record.sender_id == sender.id
        assert chat_record.receiver_id == receiver.id
        assert chat_record.text == "<>Testing chat creation!?*"
