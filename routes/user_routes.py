from flask import Blueprint, request, jsonify
from services.user_service import create_user, get_user_by_email
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash
user_bp = Blueprint("users", __name__)


@user_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body cannot be empty"}), 400

    required_fields = ["user_name", "email", "password"]
    for field in required_fields:
        if field not in data or not data[field].strip():
            return jsonify({"error": f"{field} is required"}), 400

    existing_user = get_user_by_email(data["email"])
    if existing_user:
        return jsonify({"error": "Email already registered"}), 400

    user = create_user(data["user_name"], data["email"], data["password"])

    return jsonify({
        "message": "User registered successfully!",
        "user_id": user.user_id
    }), 201

#----login
@user_bp.route("/login", methods=["POST"])
def login():
    data=request.get_json()
    submitted_email=data["email"]
    submitted_password=data["password"]
    user_details=get_user_by_email(submitted_email)
    if user_details is None:
        return jsonify({
                   "message": "Invalid Credentials"
               }), 401
    if not check_password_hash(user_details.password_hash,submitted_password):
       return jsonify({
                          "message": "Invalid Credentials"
                      }), 401
    
    token=create_access_token(identity=str(user_details.user_id))
    return jsonify({"access_token":token})