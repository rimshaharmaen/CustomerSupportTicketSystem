from flask import Flask
from flask_jwt_extended import JWTManager
from models.ticket import db
from flask_migrate import Migrate
from routes.ticket_routes import ticket_bp
from routes.user_routes import user_bp
import logging
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)

# Database Configuration
#app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tickets.db"
import os
database_url = os.environ.get("DATABASE_URL", "sqlite:///tickets.db")
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"]="some-secret-string-for-now"
jwt=JWTManager(app)

# Connect database
db.init_app(app)
Migrate=Migrate(app,db)
# Register routes
app.register_blueprint(ticket_bp)
app.register_blueprint(user_bp)
with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return "Welcome to Customer Support Ticket Management System"


if __name__ == "__main__":
    app.run(debug=True)