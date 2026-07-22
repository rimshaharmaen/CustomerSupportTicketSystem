from flask import Flask, request, jsonify
from models.ticket import db, Ticket

app = Flask(__name__)

# Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tickets.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Connect SQLAlchemy with Flask
db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()


# ---------------- HOME ----------------
@app.route("/")
def home():
    return "Welcome to Customer Support Ticket Management System"

from flask import request, jsonify
from models.ticket import Ticket


# ---------------- CREATE TICKET API ---------------- #

@app.route("/tickets", methods=["POST"])
def create_ticket():

    # Get JSON data sent by the client
    data = request.get_json()

    # Create a Ticket object
    ticket = Ticket(
        customer_name=data["customer_name"],
        email=data["email"],
        issue=data["issue"],
        priority=data["priority"]
    )

    # Tell SQLAlchemy to save this object
    db.session.add(ticket)

    # Permanently save it into the database
    db.session.commit()

    # Return a response to the client
    return jsonify({
        "message": "Ticket created successfully!",
        "ticket_id": ticket.ticket_id
    }), 201
# ---------------- CREATE TICKET ----------------
@app.route("/tickets", methods=["POST"])
def create_ticket():

    data = request.get_json()

    new_ticket = Ticket(
        customer_name=data["customer_name"],
        email=data["email"],
        issue=data["issue"],
        priority=data["priority"]
    )

    db.session.add(new_ticket)
    db.session.commit()

    return jsonify({
        "message": "Ticket created successfully!"
    }), 201


if __name__ == "__main__":
    app.run(debug=True)