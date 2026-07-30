from models.user import db, User
from werkzeug.security import generate_password_hash, check_password_hash


def create_user(user_name, email,password):

    new_user = User(
        user_name=user_name,
        email=email,
        password_hash=generate_password_hash(password)
    )

    db.session.add(new_user)
    db.session.commit()

    return new_user
#---get user by email 
def get_user_by_email(email):

    return User.query.filter_by(email=email).first()
    #we used filter by bcz email is not primary key it is other attribute column where as in getting ticket by id it was primary key
def get_user_by_id(user_id):

    return User.query.get(user_id)