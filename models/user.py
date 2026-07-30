from models.ticket import db
from datetime import datetime,timezone


class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100),unique=True, nullable=False,index=True)
    password_hash=db.Column(db.String(255),nullable=False)
    role=db.Column(db.String(255),default="Customer")

    def to_dict(self):
        return {
            "user_id":self.user_id,
            "user_name": self.user_name,
            "email": self.email,
            "role":self.role
        }
    

    