import pytest
from project.models import Chat

#unit testing make sure can create chat
def test_create_chat(session, app):
    with app.app_context():
        chat = Chat(product_id = 1, sender_id=2, receiver_id =3, text="<>Testing chat creation!?*")
        session.add(chat)
        session.commit()

        chat_record = Chat.query.first()
        assert chat_record.product_id == 1
        assert chat_record.sender_id == 2
        assert chat_record.receiver_id ==3
        assert chat_record.text == "<>Testing chat creation!?*"