from app import create_app
from models import db, Vendor, Service, Booking

app = create_app()

with app.app_context():
    Booking.query.delete()
    Service.query.delete()
    Vendor.query.delete()
    db.session.commit()

    print("All vendors and services deleted.")
