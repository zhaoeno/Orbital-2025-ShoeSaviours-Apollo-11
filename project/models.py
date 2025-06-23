from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    bio = db.Column(db.Text)
    #Store it as a filename 
    profile_pic = db.Column(db.String(200))
    #Ensure that no reviews != 0 to not make users look bad 
    rating_score = db.Column(db.Float, nullable=True, default=None)


#Shoe listng class
class ShoeList(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    brand = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    size = db.Column(db.Float, nullable=False) #Filter for size
    size_system = db.Column(db.String(10), nullable=False)  # US, UK, EU etc.
    condition = db.Column(db.String(50), nullable=False)
    shoe_type = db.Column(db.String(50), nullable=False) #Filter for shoe type
    audience = db.Column(db.String(20), nullable=False) #M, W, Kids, Unisex 
    image_filename = db.Column(db.String(255), nullable=False)


    #Establish relationship between shoe listing and user
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    user = db.relationship('User', backref='shoes')


#Vendor class
class Vendor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    bio = db.Column(db.Text, nullable=True)
    logo_pic = db.Column(db.String(200))

    #Vendor has one to many relationship with services and bookings
    services = db.relationship('Service', backref='vendor')
    bookings = db.relationship('Booking', backref='vendor')

    #Opening and closing time to make booking slots
    open_time = db.Column(db.Time, nullable=False)
    close_time = db.Column(db.Time, nullable=False)


class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vendor_id = db.Column(db.Integer, db.ForeignKey('vendor.id'), nullable=False)
    service_type = db.Column(db.String(50), nullable=False)
    service_name = db.Column(db.String(120), nullable=False)
    price = db.Column(db.String(50), nullable=True)
    #One to Many relationship
    bookings = db.relationship('Booking', backref = 'service')


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_date = db.Column(db.Date, nullable=False)
    booking_time = db.Column(db.Time, nullable=False)

    #Establsh relationship with vendor, service and user 
    vendor_id = db.Column(db.Integer, db.ForeignKey('vendor.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)








