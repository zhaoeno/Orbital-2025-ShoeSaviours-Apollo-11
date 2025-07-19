from datetime import time
from project.app import create_app
from project.models import db, Vendor, Service

#Run this in a python script ya 
#python sample_vendor.py 
app = create_app()

with app.app_context():
    vendor1 = Vendor(
        name="Sparkle Shoe Cleaning",
        bio="Expert shoe cleaning specialists using eco-friendly products.",
        logo_pic="sparkle_logo.png",
        email="contact@sparkleshoe.com",
        address="123 Clean St, Singapore 123456",
        open_time=time(9, 0), #9am
        close_time=time(18, 0) #6pm 
    )

    vendor2 = Vendor(
        name="Design Your Sole",
        bio="Creative shoe design and makeover services tailored to your style.",
        logo_pic="designyoursole_logo.png",
        email="hello@designyoursole.sg",
        address="456 Style Ave, Singapore 234567",
        open_time=time(10, 0),
        close_time=time(19, 0)
    )

    vendor3 = Vendor(
        name="Sole of Harmony",
        bio="Your one-stop shop for shoe cleaning and design.",
        logo_pic="soleharmony_logo.png",
        email="info@soleharmony.com",
        address="789 Harmony Rd, Singapore 345678",
        open_time=time(8, 30),
        close_time=time(20, 0)
    )

    db.session.add_all([vendor1, vendor2, vendor3])
    db.session.commit()

    services = [
        Service(vendor_id=vendor1.id, service_type='cleaning', service_name='Basic Shoe Cleaning', price='15.00'),
        Service(vendor_id=vendor1.id, service_type='cleaning', service_name='Deep Cleaning & Conditioning', price='30.00'),
        Service(vendor_id=vendor1.id, service_type='cleaning', service_name='Sole Whitening', price='20.00'),

        Service(vendor_id=vendor2.id, service_type='design', service_name='Custom Shoe Painting', price='50.00'),
        Service(vendor_id=vendor2.id, service_type='design', service_name='Shoe Patch & Repair', price='40.00'),
        Service(vendor_id=vendor2.id, service_type='design', service_name='Unique Shoe Accessories', price='25.00'),

        Service(vendor_id=vendor3.id, service_type='cleaning', service_name='Express Cleaning', price='18.00'),
        Service(vendor_id=vendor3.id, service_type='design', service_name='Personalised Design', price='60.00'),
    ]

    db.session.add_all(services)
    db.session.commit()

    print("All shoes added yay")

