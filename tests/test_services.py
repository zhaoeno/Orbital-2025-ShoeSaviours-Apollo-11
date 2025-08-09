import pytest
from datetime import datetime, timedelta, time, date
from project.models import Vendor, Service, Booking, User
from project.models import db

#Sample fixturess
@pytest.fixture
def sample_vendor(session):
    vendor = Vendor(
        name="Test Vendor",
        open_time=time(9,0),
        close_time=time(17,0),
        email="vendor@test.com",
        address="789 Vendor Test Lane"
    )
    session.add(vendor)
    session.flush()
    return vendor

@pytest.fixture
def sample_service(session, sample_vendor):
    service = Service(
        vendor_id=sample_vendor.id,
        service_name="I love cleaning",
        service_type="Cleaning"
    )
    session.add(service)
    session.flush()
    return service

@pytest.fixture
def sample_user(session):
    user = User(username="tester", email="tester@example.com", password_hash="hash")
    session.add(user)
    session.flush()
    session.commit()
    return user

#Test if can open shoe makeover page
def test_shoe_makeover_page(client, session, login_user, sample_user, sample_vendor):
    login_user(sample_user)
    session.commit()

    res = client.get("/shoe_makeover")
    assert res.status_code == 200
    assert sample_vendor.name.encode() in res.data

#Test if can open the vendor page  (default cleaning) 
def test_vendor_info_page_default(client, session, login_user, sample_user, sample_vendor):
    login_user(sample_user)
    session.commit()

    res = client.get(f"/vendor/{sample_vendor.id}")
    assert res.status_code == 200
    assert b"cleaning" in res.data

#Test if can open if i manually click on other sections like design 
def test_vendor_info_page_design_section(client, session, login_user, sample_user, sample_vendor):
    login_user(sample_user)
    session.commit()

    res = client.get(f"/vendor/{sample_vendor.id}?section=design")
    assert res.status_code == 200
    assert b"design" in res.data

#test if login user can access the booking page for vendor adn service
def test_book_service_get(client, session, login_user, sample_user, sample_vendor, sample_service):
    login_user(sample_user)
    session.commit()

    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    res = client.get(f"/vendor/{sample_vendor.id}/book-service?date={tomorrow}&service_name={sample_service.service_name}")
    assert res.status_code == 200
    assert b"Book Now" in res.data

#Test if user book service via post request 
def test_book_service_post(client, session, login_user, sample_user, sample_vendor, sample_service):
    login_user(sample_user)
    session.commit()

    tomorrow = date.today() + timedelta(days=1)
    slot_time = time(9, 0)
    slot_str = slot_time.strftime("%H:%M")

    form_data = {
        "date": tomorrow.isoformat(),
        "service_name": sample_service.service_name,
        "slot_time": slot_str
    }
  
    res = client.post(f"/vendor/{sample_vendor.id}/book-service", data=form_data, follow_redirects=True)
    assert res.status_code == 200
    assert b"Thank" in res.data

    booking = db.session.query(Booking).filter_by(user_id=sample_user.id, vendor_id=sample_vendor.id).first()
    assert booking is not None
    assert booking.booking_time == slot_time
    assert booking.booking_date == tomorrow

#check if slot is gone after I booked 
def test_slot_disappears_after_booking(client, session, login_user, sample_user, sample_vendor, sample_service):
    login_user(sample_user)
    session.commit()

    tomorrow = date.today() + timedelta(days=1)
    slot_start = time(10, 0)
    req_end = (datetime.combine(tomorrow, slot_start) + timedelta(minutes=60)).time()
    slot_display = f"{slot_start.strftime('%H:%M')} to {req_end.strftime('%H:%M')}"
    slot_str = slot_start.strftime("%H:%M")

    client.post(
        f"/vendor/{sample_vendor.id}/book-service",
        data={
            "date": tomorrow.isoformat(),
            "service_name": sample_service.service_name,
            "slot_time": slot_str
        },
        follow_redirects=True
    )

    res = client.get(f"/vendor/{sample_vendor.id}/book-service?date={tomorrow.isoformat()}&service_name={sample_service.service_name}")
    assert res.status_code == 200
    assert slot_display.encode() not in res.data

