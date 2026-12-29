from flask import Blueprint, request, jsonify, render_template
from werkzeug.security import generate_password_hash
from models.user import User
from repositories.user_repository import UserRepository

signup_blueprint = Blueprint('signup', __name__)

@signup_blueprint.route('/sign-up', methods=['GET'])
def sign_up():
    return render_template('sign-up.html')

@signup_blueprint.route('/sign-up', methods=['POST'])
def register_user():
    first_name = request.form['first-name']
    last_name = request.form['last-name']
    email = request.form['email']
    password = request.form['password']
    hashed_password = generate_password_hash(
        password,
        method='pbkdf2:sha256'
    )

    user = User(
        email=email,
        password=hashed_password,
        first_name=first_name,
        last_name=last_name
    )

    user_repository = UserRepository()
    user_repository.create_user(user)

    return jsonify({
        'success': True
    })