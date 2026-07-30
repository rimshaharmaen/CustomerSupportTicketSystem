import logging
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import Blueprint, request, jsonify
from services.user_service import get_user_by_id
from services.ticket_service import (
    create_ticket,
    get_all_tickets,
    get_ticket_by_id,
    update_ticket,
    get_ticket_by_user,
    delete_ticket
)


ticket_bp = Blueprint("tickets", __name__)


# CREATE TICKET
@ticket_bp.route("/tickets", methods=["POST"])
@jwt_required()
def create_ticket_route():

    try:
        current_user_id=get_jwt_identity()
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Request body cannot be empty"
            }), 400


        required_fields = [
            "customer_name",
            "email",
            "issue",
            "priority"
        ]


        for field in required_fields:
            if field not in data or not data[field].strip():
                return jsonify({
                    "error": f"{field} is required"
                }), 400


        if "@" not in data["email"]:
            return jsonify({
                "error": "Invalid email address"
            }), 400


        allowed_priorities = [
            "Low",
            "Medium",
            "High"
        ]


        if data["priority"] not in allowed_priorities:
            return jsonify({
                "error": "Priority must be Low, Medium or High"
            }), 400


        ticket = create_ticket(
            data["customer_name"],
            data["email"],
            data["issue"],
            data["priority"],
            current_user_id
        )


        return jsonify({
            "message": "Ticket created successfully!",
            "ticket_id": ticket.ticket_id
        }), 201


    except Exception as e:
        logging.exception("Error Creating Ticket")
        return jsonify({
            "error": "Something went wrong"
        }), 500



# GET ALL TICKETS
@ticket_bp.route("/tickets", methods=["GET"])
@jwt_required()
def get_tickets():
    current_user_id=get_jwt_identity()
    user=get_user_by_id(current_user_id)
    if user.role == "Admin":
       tickets = get_all_tickets()
    else:
        tickets=get_ticket_by_user(current_user_id)

    result = []

    for ticket in tickets:
        result.append(ticket.to_dict())

    return jsonify(result)


# GET SINGLE TICKET
@ticket_bp.route("/tickets/<int:ticket_id>", methods=["GET"])
@jwt_required()
def get_ticket(ticket_id):
    
    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        return jsonify({
            "message": "Ticket not found"
        }), 404


    return jsonify(
        ticket.to_dict()
    )



# UPDATE
Allowed_Status={"Open","In Progress", "Closed"}
@ticket_bp.route("/tickets/<int:ticket_id>", methods=["PUT"])
@jwt_required()
def update_ticket_route(ticket_id):
    current_user_id=get_jwt_identity()
    user=get_user_by_id(current_user_id)
    if user.role !="Admin":
        return jsonify({"message": "Only Admins can delete tickets"}),403
    data = request.get_json()


    if "status" not in data:
        return jsonify({
            "message": "Status is required"
        }), 400

    if data["status"] not in Allowed_Status:
       return jsonify({
        "message":f"Status must be one of {Allowed_Status}"
       })
    ticket = update_ticket(
        ticket_id,
        data["status"]
    )


    if ticket is None:
        return jsonify({
            "message": "Ticket not found"
        }), 404


    return jsonify({
        "message": "Ticket updated successfully",
        "ticket_id": ticket.ticket_id,
        "status": ticket.status
    })



# DELETE
@ticket_bp.route("/tickets/<int:ticket_id>", methods=["DELETE"])
@jwt_required()
def delete_ticket_route(ticket_id):
    current_user_id=get_jwt_identity()
    user=get_user_by_id(current_user_id)
    if user.role !="Admin":
       return jsonify({"message": "Only Admins can delete tickets"}),403
    ticket = delete_ticket(ticket_id)


    if ticket is None:
        return jsonify({
            "message": "Ticket not found"
        }), 404


    return jsonify({
        "message": "Ticket deleted successfully"
    })