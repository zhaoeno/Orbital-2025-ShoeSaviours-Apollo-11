import pytest
from project.models import User
from werkzeug.security import check_password_hash, generate_password_hash

#Make pytest fixtures 
@pytest.fixture
def new_user():
    return {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "Passw0rd!",
        "confirmation": "Passw0rd!"
    }

@pytest.fixture
def logged_in_user(client, session, new_user):
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash(new_user["password"])
    )
    session.add(user)
    session.commit()

    client.post("/login", data={
        "username": new_user["username"],
        "password": new_user["password"]
    })

    yield client


#Testing for register 
def test_register_get(client):
    res = client.get("/register")
    assert res.status_code == 200
    assert b"Register" in res.data

def test_register_success(client, session, new_user):
    res = client.post("/register", data=new_user, follow_redirects=True)
    assert res.status_code == 200
    assert b"Login" in res.data

    user = session.query(User).filter_by(username=new_user["username"]).first()
    assert user is not None
    assert user.email == new_user["email"]
    assert check_password_hash(user.password_hash, new_user["password"])

#Edge Case for Register: Missing Fields 
def test_register_missing_fields(client):
    res = client.post("/register", data={"username": ""})
    assert b"PLEASE FILL UP ALL BOXES!" in res.data

#Edge Case for Register: Username taken 
def test_register_username_taken(client, session, new_user):
    user = User(
        username=new_user["username"],
        email="other@example.com",
        password_hash=generate_password_hash("somepassword")
    )
    session.add(user)
    session.commit()

    res = client.post("/register", data=new_user)
    assert b"Username taken" in res.data

#Edge Case Register: Email Taken 
def test_register_email_taken(client, session, new_user):
    user = User(
        username="otheruser",
        email=new_user["email"],
        password_hash=generate_password_hash("somepA$$sword")
    )
    session.add(user)
    session.commit()

    res = client.post("/register", data=new_user)
    assert b"Email already registered!" in res.data


#Testing for Login
def test_login_get(client):
    res = client.get("/login")
    assert res.status_code == 200
    assert b"Login" in res.data

def test_login_success(client, session, new_user):
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash(new_user["password"])
    )
    session.add(user)
    session.commit()

    res = client.post("/login", data={
        "username": new_user["username"],
        "password": new_user["password"]
    }, follow_redirects=True)

    assert res.status_code == 200
    assert b"Logout" in res.data or b"Profile" in res.data

#Edge Case for Login: Wrong Password 
def test_login_wrong_password(client, session, new_user):
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash("correctpassword")
    )
    session.add(user)
    session.commit()

    res = client.post("/login", data={
        "username": new_user["username"],
        "password": "wrongpass"
    })
    assert b"Wrong password" in res.data


#Logout
def test_logout(logged_in_user):
    res = logged_in_user.get("/logout", follow_redirects=True)
    assert res.status_code == 200
    assert b"Register" in res.data


#Changing Password 
def test_changepassword_get(client):
    res = client.get("/change")
    assert res.status_code == 200
    assert b"Change" in res.data

def test_changepassword_success(client, session, new_user):
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash("OldPass1!")
    )
    session.add(user)
    session.commit()

    res = client.post("/change", data={
        "username": new_user["username"],
        "password": "NewPass1!",
        "confirmation": "NewPass1!"
    }, follow_redirects=True)

    assert res.status_code == 200
    assert b"Login" in res.data or b"Username" in res.data

    updated_user = session.query(User).filter_by(username=new_user["username"]).first()
    assert check_password_hash(updated_user.password_hash, "NewPass1!")

#Edge Case for Change Password 
def test_changepassword_mismatch(client, session, new_user):
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash("OldPass1!")
    )
    session.add(user)
    session.commit()

    res = client.post("/change", data={
        "username": new_user["username"],
        "password": "NewPass1!",
        "confirmation": "WrongPass1!"
    })
    assert b"Password does not match confirmation" in res.data

#Edge Case Change Password for some account that does not exist
def test_change_user_not_found(client):
    res = client.post("/change", data={
        "username": "ghost",
        "password": "NewPass1!",
        "confirmation": "NewPass1!"
    })
    assert b"Account does not exist" in res.data

#Edge Case: Missing Fields 
def test_change_missing_fields(client):
    res = client.post("/change", data={
        "username": "",
        "password": "",
        "confirmation": ""
    })
    assert b"PLEASE FILL IN ALL BOXES" in res.data