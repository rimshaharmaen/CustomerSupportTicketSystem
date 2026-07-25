from flask import Flask
from models.ticket import db
from flask_migrate import Migrate
from routes.ticket_routes import ticket_bp
import logging
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)

# Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tickets.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Connect database
db.init_app(app)
Migrate=Migrate(app,db)
# Register routes
app.register_blueprint(ticket_bp)




@app.route("/")
def home():
    return "Welcome to Customer Support Ticket Management System"


if __name__ == "__main__":
    app.run(debug=True)