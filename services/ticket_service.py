from models.ticket import db, Ticket
from models.user import User


# CREATE
def create_ticket(customer_name, email, issue, priority,created_by):

    new_ticket = Ticket(
        customer_name=customer_name,
        email=email,
        issue=issue,
        priority=priority,
        created_by=created_by
    )

    db.session.add(new_ticket)
    db.session.commit()

    return new_ticket


# GET ALL
def get_all_tickets():

    return Ticket.query.all()


# GET SINGLE
def get_ticket_by_id(ticket_id):

    return Ticket.query.get(ticket_id)

#get ticket by user
def get_ticket_by_user(user_id):
    return Ticket.query.filter_by(created_by=user_id).all()
# UPDATE
def update_ticket(ticket_id, status):

    ticket = Ticket.query.get(ticket_id)

    if not ticket:
        return None

    ticket.status = status

    db.session.commit()

    return ticket


# DELETE
def delete_ticket(ticket_id):

    ticket = Ticket.query.get(ticket_id)

    if not ticket:
        return None

    db.session.delete(ticket)
    db.session.commit()

    return ticket