import pytest
import io
import flask
from project.models import db, User, Shoe, Booking, Post, Vendor, Service
from datetime import datetime, date, timedelta, time
from pytz import timezone

#test that homepage able to load (integration)
def test_load_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"shoeSaviours!" in response.data

#test profile page able to load for user (integration)
def test_profile_route(client, session, login_user):
    user=User(id=1, username="testing", email="testing@testing.com", password_hash="testing")
    session.add(user)
    session.commit()
    login_user(user) #login

    response = client.get("/profile")

    assert response.status_code == 200
    assert b"Hello, testing!" in response.data


#test make sure can edit profile (integration)
def test_edit_profile(client,session,login_user):
    user=User(id=1, username="testing", email="testing@testing.com", password_hash="testing")
    session.add(user)
    session.commit()
    login_user(user) #login

    data = {'email': 'testing@testing.com', 'bio': 'testing',}
    response = client.post('/edit_profile', data=data, follow_redirects=True)
    assert b"Profile updated successfully!" in response.data

#ok now testing the EDGE CASES, the basic ones seem to work alr

#test to make sure only valid file type can upload
def test_only_valid_file_edit_profile(client, session, login_user):
    user=User(id=1, username="testing", email="testing@testing.com", password_hash="testing")
    session.add(user)
    session.commit()
    login_user(user) #login

    data = {'email': 'testing@testing.com', 'bio': 'testing', 'profile_pic': (io.BytesIO(b"invalid testing"), "invalid_pfp.pdf")}
    response = client.post('/edit_profile', data=data, content_type="multipart/form-data", follow_redirects=True) #need to upload file
    assert b"Profile updated successfully!" not in response.data
    assert b"Please upload an image file (png, jpg, jpeg, gif)." in response.data

#test that only user can delete their own booking
def test_only_user_can_delete_own_booking(client, session, login_user):
    actual_user = User(id=1, username="actual_user", email="actual_user@testing.com", password_hash="actual_user")
    session.add(actual_user)
    session.commit()
    login_user(actual_user) #login

    other_user = User(id=2, username="other_user", email="other_user@testing.com", password_hash="other_user")
    session.add(other_user)
    session.commit()

    #vendor for test
    vendor = Vendor(name="Sparkle Shoe Cleaning",bio="Expert shoe cleaning specialists using eco-friendly products.",logo_pic="sparkle_logo.png",email="contact@sparkleshoe.com",address="123 Clean St, Singapore 123456", open_time=time(9, 0), close_time=time(18, 0))
    session.add(vendor)
    session.commit()
    #service for test
    service = Service(vendor_id=vendor.id, service_type='cleaning', service_name='Basic Shoe Cleaning', price='15.00')
    session.add(service)
    session.commit()

    #booking from another person
    other_user_booking = Booking(id=10, booking_date=date.today(), booking_time=datetime.now().time(), vendor_id=vendor.id, service_id=service.id, user_id=other_user.id)
    session.add(other_user_booking)
    session.commit()

    response=client.post(f"/cancel-booking/{other_user_booking.id}", follow_redirects=True)

    assert b"You do not have permission to cancel this booking." in response.data
    assert db.session.get(Booking, other_user_booking.id) is not None


    