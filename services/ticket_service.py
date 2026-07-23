from models.ticket import db, Ticket


# CREATE
def create_ticket(customer_name, email, issue, priority):

    new_ticket = Ticket(
        customer_name=customer_name,
        email=email,
        issue=issue,
        priority=priority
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