from flask import Blueprint, request, jsonify
from services.ticket_service import (
    create_ticket,
    get_all_tickets,
    get_ticket_by_id,
    update_ticket,
    delete_ticket
)


ticket_bp = Blueprint("tickets", __name__)


# CREATE TICKET
@ticket_bp.route("/tickets", methods=["POST"])
def create_ticket_route():

    try:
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
            data["priority"]
        )


        return jsonify({
            "message": "Ticket created successfully!",
            "ticket_id": ticket.ticket_id
        }), 201


    except Exception:

        return jsonify({
            "error": "Something went wrong"
        }), 500



# GET ALL TICKETS
@ticket_bp.route("/tickets", methods=["GET"])
def get_tickets():

    tickets = get_all_tickets()

    result = []

    for ticket in tickets:

        result.append({
            "ticket_id": ticket.ticket_id,
            "customer_name": ticket.customer_name,
            "email": ticket.email,
            "issue": ticket.issue,
            "priority": ticket.priority,
            "status": ticket.status,
            "created_at": ticket.created_at.isoformat()
        })


    return jsonify(result)



# GET SINGLE TICKET
@ticket_bp.route("/tickets/<int:ticket_id>", methods=["GET"])
def get_ticket(ticket_id):

    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        return jsonify({
            "message": "Ticket not found"
        }), 404


    return jsonify({
        "ticket_id": ticket.ticket_id,
        "customer_name": ticket.customer_name,
        "email": ticket.email,
        "issue": ticket.issue,
        "priority": ticket.priority,
        "status": ticket.status,
        "created_at": ticket.created_at.isoformat()
    })



# UPDATE
@ticket_bp.route("/tickets/<int:ticket_id>", methods=["PUT"])
def update_ticket_route(ticket_id):

    data = request.get_json()


    if "status" not in data:
        return jsonify({
            "message": "Status is required"
        }), 400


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
def delete_ticket_route(ticket_id):

    ticket = delete_ticket(ticket_id)


    if ticket is None:
        return jsonify({
            "message": "Ticket not found"
        }), 404


    return jsonify({
        "message": "Ticket deleted successfully"
    })