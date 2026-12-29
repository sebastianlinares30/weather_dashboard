from flask import Blueprint, request, jsonify, render_template, session
from werkzeug.security import check_password_hash
from repositories.user_repository import UserRepository

login_blueprint = Blueprint('login', __name__)

@login_blueprint.route('/login', methods=['GET'])
def login_page():
    return render_template('login.html')

@login_blueprint.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']
    user_repository = UserRepository()
    result = user_repository.find_user_by_email(email)

    if result is not None:
        user_id = result[0]
        stored_password = result[1]

        if check_password_hash(stored_password, password):
            session['user_id'] = user_id

            return jsonify({
                'success': True
            })

    return jsonify({
        'success': False
    })
