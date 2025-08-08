from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from pytz import timezone

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    bio = db.Column(db.Text)
    # Store it as a filename 
    profile_pic = db.Column(db.String(200))
    # Ensure that no reviews != 0 to not make users look bad 
    rating_score = db.Column(db.Float, nullable=True, default=None)

    # Add cascades to child relationships to prevent orphans
    shoes = db.relationship('Shoe', backref='user', cascade='all, delete-orphan')
    shoe_filter_history = db.relationship('ShoeFilterHistory', backref='user', cascade='all, delete-orphan')
    bookings = db.relationship('Booking', backref='user', cascade='all, delete-orphan')
    posts = db.relationship('Post', backref='author', cascade='all, delete-orphan')
    comments = db.relationship('Comment', backref='author', cascade='all, delete-orphan')
    likes = db.relationship('Like', backref='user', cascade='all, delete-orphan')
    sent_chats = db.relationship('Chat', foreign_keys='Chat.sender_id', backref='sender', cascade='all, delete-orphan')
    received_chats = db.relationship('Chat', foreign_keys='Chat.receiver_id', backref='receiver', cascade='all, delete-orphan')


# Shoe listing class
class Shoe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    brand = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    size = db.Column(db.Float, nullable=False)  # Filter for size
    size_system = db.Column(db.String(10), nullable=False)  # US, UK, EU etc.
    condition = db.Column(db.String(50), nullable=False)
    shoe_type = db.Column(db.String(50), nullable=False)  # Filter for shoe type
    audience = db.Column(db.String(20), nullable=False)  # M, W, Kids, Unisex 
    image_filename = db.Column(db.String(255), nullable=False)

    # Establish relationship between shoe listing and user
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_shoe_user_id'), nullable=False)

    # Use backref with cascade to standardize like Post (so deleting a shoe deletes its chats)
    chats = db.relationship(
        'Chat',
        backref='product',
        cascade='all, delete-orphan'
    )


class Vendor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    bio = db.Column(db.Text, nullable=True)
    logo_pic = db.Column(db.String(200))

    email = db.Column(db.String(120), nullable=False)
    address = db.Column(db.String(255), nullable=False)

    # Opening and closing time to make booking slots
    open_time = db.Column(db.Time, nullable=False)
    close_time = db.Column(db.Time, nullable=False)

    services = db.relationship('Service', backref='vendor', cascade='all, delete-orphan')
    bookings = db.relationship('Booking', backref='vendor', cascade='all, delete-orphan')


class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vendor_id = db.Column(db.Integer, db.ForeignKey('vendor.id', ondelete='CASCADE', name='fk_service_vendor_id'), nullable=False)
    service_type = db.Column(db.String(50), nullable=False)
    service_name = db.Column(db.String(120), nullable=False)
    price = db.Column(db.String(50), nullable=True)

    bookings = db.relationship('Booking', backref='service', cascade='all, delete-orphan')


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_date = db.Column(db.Date, nullable=False)
    booking_time = db.Column(db.Time, nullable=False)

    vendor_id = db.Column(db.Integer, db.ForeignKey('vendor.id', ondelete='CASCADE', name='fk_booking_vendor_id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id', ondelete='CASCADE', name='fk_booking_service_id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_booking_user_id'), nullable=True)


# To train ML lol
class ShoeFilterHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_filter_user_id'))
    price = db.Column(db.String(50))
    size = db.Column(db.Float)
    size_system = db.Column(db.String(10))
    condition = db.Column(db.String(50))
    shoe_type = db.Column(db.String(50))
    audience = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone("Asia/Singapore")))


# Chat System from sheremaine
class Chat(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    product_id = db.Column(db.Integer, db.ForeignKey('shoe.id', ondelete='CASCADE', name='fk_chat_product_id'), nullable=False)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_chat_sender_id'), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_chat_receiver_id'), nullable=False)

    text = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone("Asia/Singapore")))


# Post for Community Forum
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    image_filename = db.Column(db.String(255), nullable=False)
    caption = db.Column(db.Text, nullable=True)
    created_on = db.Column(db.DateTime, default=lambda: datetime.now(timezone("Asia/Singapore")))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_post_user_id'), nullable=False)

    likes = db.relationship('Like', cascade='all,delete', backref='post')
    comments = db.relationship('Comment', cascade='all,delete', backref='post')


# Likes for Community Forum
class Like(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_like_user_id'), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id', ondelete='CASCADE', name='fk_like_post_id'), nullable=False)

    # only want to let them like max once
    __table_args__ = (db.UniqueConstraint('user_id', 'post_id', name='no_duplicate_likes_for_post'),)


# Comment for Community Forum
class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text_comment = db.Column(db.Text, nullable=False)
    created_on = db.Column(db.DateTime, default=lambda: datetime.now(timezone("Asia/Singapore")))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE', name='fk_comment_user_id'), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id', ondelete='CASCADE', name='fk_comment_post_id'), nullable=False)


