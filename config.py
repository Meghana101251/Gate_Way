from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from flask_login import UserMixin

db = SQLAlchemy()
class Visitor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(20), nullable=False)
    photo = db.Column(db.String(200), nullable=False)
    purpose = db.Column(db.String(200), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    block = db.Column(db.String(100), nullable=False)
    meeting_target = db.Column(db.String(20), nullable=False)
    faculty_email = db.Column(db.String(100), nullable=True)
    faculty_name = db.Column(db.String(100), nullable=True)  
    entry_time = db.Column(db.DateTime, default=datetime.utcnow)
    faculty_approval_time = db.Column(db.DateTime, nullable=True)
    arrival_time = db.Column(db.DateTime, nullable=True)
    ack_time = db.Column(db.DateTime, nullable=True)
    ack_time = db.Column(db.DateTime, nullable=True)
    exit_time = db.Column(db.DateTime, nullable=True)
    ack_message = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f'<Visitor {self.name}>'


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

    def __repr__(self):
        return f'<User {self.email}>'