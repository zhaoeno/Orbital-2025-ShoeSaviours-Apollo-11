import pytest
from project.models import User, db
from werkzeug.security import check_password_hash, generate_password_hash

@pytest.fixture
def new_user():
    return {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "Passw0rd!",
        "confirmation": "Passw0rd!"
    }

@pytest.fixture
def logged_in_client(client, new_user):
    # Create user in DB with hashed password
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash(new_user["password"])
    )
    db.session.add(user)
    db.session.commit()

    # Log in user via client
    client.post("/login", data={
        "username": new_user["username"],
        "password": new_user["password"]
    })

    yield client

def test_register_get(client):
    res = client.get("/register")
    assert res.status_code == 200
    assert b"Register" in res.data

def test_register_post_success(client, new_user):
    res = client.post("/register", data=new_user, follow_redirects=True)
    assert res.status_code == 200
    assert b"Login" in res.data  # redirected to login page
    user = User.query.filter_by(username=new_user["username"]).first()
    assert user is not None
    assert user.email == new_user["email"]
    assert check_password_hash(user.password_hash, new_user["password"])

def test_register_post_missing_fields(client):
    res = client.post("/register", data={"username": ""})
    assert b"PLEASE FILL UP ALL BOXES!" in res.data

def test_register_post_username_taken(client, new_user):
    # Add existing user with same username
    user = User(
        username=new_user["username"],
        email="other@example.com",
        password_hash=generate_password_hash("somepassword")
    )
    db.session.add(user)
    db.session.commit()

    res = client.post("/register", data=new_user)
    assert b"Username taken" in res.data

def test_register_post_email_taken(client, new_user):
    # Add existing user with same email
    user = User(
        username="otheruser",
        email=new_user["email"],
        password_hash=generate_password_hash("somepassword")
    )
    db.session.add(user)
    db.session.commit()

    res = client.post("/register", data=new_user)
    assert b"Email already registered!" in res.data

def test_login_get(client):
    res = client.get("/login")
    assert res.status_code == 200
    assert b"Login" in res.data

def test_login_post_success(client, new_user):
    # Create user with hashed password
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash(new_user["password"])
    )
    db.session.add(user)
    db.session.commit()

    res = client.post("/login", data={
        "username": new_user["username"],
        "password": new_user["password"]
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Logout" in res.data or b"Profile" in res.data

def test_login_post_wrong_password(client, new_user):
    user = User(
        username=new_user["username"],
        email=new_user["email"],
        password_hash=generate_password_hash("correctpassword")
    )
    db.session.add(user)
    db.session.commit()

    res = client.post("/login", data={
        "username": new_user["username"],
        "password": "wrongpass"
    })
    assert b"Wrong password" in res.data

def test_logout(logged_in_client):
    res = logged_in_client.get("/logout", follow_redirects=True)
    assert res.status_code == 200
    assert b"Register" in res.data 
