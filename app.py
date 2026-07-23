from flask import Flask
from models.ticket import db
from routes.ticket_routes import ticket_bp

app = Flask(__name__)

# Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tickets.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Connect database
db.init_app(app)

# Register routes
app.register_blueprint(ticket_bp)

# Create tables
with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return "Welcome to Customer Support Ticket Management System"


if __name__ == "__main__":
    app.run(debug=True)