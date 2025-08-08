import pytest
from project.models import Chat, User, Shoe
from datetime import datetime, timedelta
from pytz import timezone

#Integration testing (send message)
def test_send_message(client, session, login_user):
    sender = User(id=1, username = "buyer", email="buyer@test.com", password_hash="test")
    receiver = User(id=2, username= "seller", email="seller@test.com", password_hash="test")
    shoe = Shoe(id=3, 
                name="Bata Shoes", 
                brand="Bata", 
                price=100, 
                size=10, 
                size_system="US", 
                condition="New", 
                shoe_type="Professional", 
                audience="Men", 
                image_filename="bata.jpg", 
                user_id=receiver.id)

    session.add_all([sender,receiver,shoe])
    session.commit()

    login_user(sender)


    #simulate post request  
    response = client.post("/chat?product_id=3&other_user_id=2", data={"message": "When to meet?"}, follow_redirects=True)

    #test to make sure request success, message saved and the content correct in database 
    assert response.status_code == 200
    assert session.query(Chat).count() == 1
    first_chat = session.query(Chat).first()
    assert first_chat.text == "When to meet?"


#Integration testing (chat history if can see)
def test_chat_history(client, session, login_user):
    sender = User(id=1, username = "buyer", email="buyer@test.com", password_hash="test")
    receiver = User(id=2, username= "seller", email="seller@test.com", password_hash="test")
    shoe = Shoe(id=3, 
                name="Bata Shoes", 
                brand="Bata", 
                price=100, 
                size=10, 
                size_system="US", 
                condition="New", 
                shoe_type="Professional", 
                audience="Men", 
                image_filename="bata.jpg", 
                user_id=receiver.id)

    chat_sender = Chat(product_id=3, sender_id=1, receiver_id=2, text="Hi!!")
    chat_receiver = Chat(product_id=3, sender_id=1, receiver_id=2, text="Hi!!!")

    session.add_all([sender,receiver,shoe, chat_sender, chat_receiver])
    session.commit()

    login_user(sender)

    #test that successful load and messages sent will appear
    response = client.get("/chat?product_id=3&other_user_id=2")
    assert response.status_code == 200
    assert b"Hi!!" in response.data
    assert b"Hi!!!" in response.data 


#Integration testing (see most recent convo in my_chat)
def test_show_latest_convo(client, session, login_user):
    sender = User(id=1, username = "buyer", email="buyer@test.com", password_hash="test")
    receiver = User(id=2, username= "seller", email="seller@test.com", password_hash="test")
    shoe = Shoe(id=3, 
                name="Bata Shoes", 
                brand="Bata", 
                price=100, 
                size=10, 
                size_system="US", 
                condition="New", 
                shoe_type="Professional", 
                audience="Men", 
                image_filename="bata.jpg", 
                user_id=receiver.id)


    #have to put the timing for this if not got error :/
    old_message = Chat(product_id=3, sender_id=1, receiver_id=2, text="old message", timestamp=datetime.now(timezone("Asia/Singapore")) - timedelta(days=2))
    latest_message = Chat(product_id=3, sender_id=2, receiver_id=1, text="latest message", timestamp=datetime.now(timezone("Asia/Singapore")))

    session.add_all([sender,receiver,shoe, old_message, latest_message])
    session.commit()

    login_user(sender)
    
    #test for successful load and message shown
    response = client.get("/my_chats")
    print(response.data.decode('utf-8'))
    assert response.status_code == 200
    assert b"latest message" in response.data #following the tempplate what will see


