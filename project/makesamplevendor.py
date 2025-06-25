from datetime import time
from app import db
from app.models import Vendor, Service  # adjust 'app.models' if your import path is different

# Create Vendors
vendor1 = Vendor(
    name="Sparkle Shoe Cleaning",
    bio="Expert shoe cleaning specialists using eco-friendly products.",
    logo_pic="sparkle_logo.png",
    open_time=time(9, 0),
    close_time=time(18, 0)
)

vendor2 = Vendor(
    name="Design Your Sole",
    bio="Creative shoe design and makeover services tailored to your style.",
    logo_pic="designyoursole_logo.png",
    open_time=time(10, 0),
    close_time=time(19, 0)
)

db.session.add(vendor1)
db.session.add(vendor2)
db.session.commit()

# Add services for Sparkle Shoe Cleaning
service1 = Service(vendor_id=vendor1.id, service_type='cleaning', service_name='Basic Shoe Cleaning', price='15.00')
service2 = Service(vendor_id=vendor1.id, service_type='cleaning', service_name='Deep Cleaning & Conditioning', price='30.00')
service3 = Service(vendor_id=vendor1.id, service_type='cleaning', service_name='Sole Whitening', price='20.00')

# Add services for Design Your Sole
service4 = Service(vendor_id=vendor2.id, service_type='design', service_name='Custom Shoe Painting', price='50.00')
service5 = Service(vendor_id=vendor2.id, service_type='design', service_name='Shoe Patch & Repair', price='40.00')
service6 = Service(vendor_id=vendor2.id, service_type='design', service_name='Unique Shoe Accessories', price='25.00')

db.session.add_all([service1, service2, service3, service4, service5, service6])
db.session.commit()

print("Vendors and services added!")
