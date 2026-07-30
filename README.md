# Customer Support Ticket System

A backend REST API for managing customer support tickets, built with Flask, SQLAlchemy, and JWT authentication. Supports role-based access control, allowing customers to create and view their own tickets, and admins to manage all tickets.

**Live API:** https://customersupportticketsystem-api.onrender.com

## Features

- User registration and login with hashed passwords (Werkzeug)
- JWT-based authentication for protected routes
- Role-based access control (Customer / Admin)
  - Customers can create tickets and view only their own tickets
  - Admins can view, update, and delete any ticket
- Full CRUD for support tickets (create, read, update, delete)
- Input validation (required fields, email format, priority/status whitelisting)
- Automated tests with pytest covering auth and role-based permissions
- Deployed on Render with PostgreSQL

## Tech Stack

- **Language:** Python
- **Framework:** Flask
- **Database:** PostgreSQL (production), SQLite (local development)
- **ORM:** SQLAlchemy
- **Authentication:** Flask-JWT-Extended
- **Testing:** pytest
- **Deployment:** Render, Gunicorn

## API Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|--------------|----------------|
| POST | `/register` | Register a new user | No |
| POST | `/login` | Log in, returns JWT token | No |
| POST | `/tickets` | Create a new ticket | Yes |
| GET | `/tickets` | List tickets (own for customers, all for admins) | Yes |
| GET | `/tickets/<id>` | Get a single ticket | Yes |
| PUT | `/tickets/<id>` | Update ticket status | Yes (Admin only) |
| DELETE | `/tickets/<id>` | Delete a ticket | Yes (Admin only) |

## Running Locally

```bash
git clone https://github.com/rimshaharmaen/CustomerSupportTicketSystem.git
cd CustomerSupportTicketSystem
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py


Author
Rimsha Harmaen
