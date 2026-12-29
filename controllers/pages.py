from flask import Blueprint, render_template, session, redirect

index_blueprint = Blueprint('index', __name__)

@index_blueprint.route('/', methods=['GET'])
def home():
    return render_template('login.html')

@index_blueprint.route('/dashboard', methods=['GET'])
def dashboard():
    if 'user_id' not in session:
        return redirect('/')

    return render_template('index.html')