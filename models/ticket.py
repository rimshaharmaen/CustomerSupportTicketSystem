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
    created_by=db.Column(db.Integer,db.ForeignKey("users.user_id"),nullable=True)

    def to_dict(self):
        return {
            "ticket_id":self.ticket_id,
            "customer_name": self.customer_name,
            "email": self.email,
            "issue": self.issue,
            "priority": self.priority,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "created_by":self.created_by
        }
        