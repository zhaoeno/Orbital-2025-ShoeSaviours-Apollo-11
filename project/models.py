from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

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

