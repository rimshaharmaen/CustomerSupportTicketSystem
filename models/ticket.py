from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
# Create the SQLAlchemy database object
db = SQLAlchemy()


class Ticket(db.Model):
    __tablename__ = "tickets"

    ticket_id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    issue = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Open")
    created_at=db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))