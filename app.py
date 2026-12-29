from flask import Flask
from controllers.pages import index_blueprint
from controllers.upload import upload_blueprint
from controllers.weather import weather_blueprint
from controllers.login_controller import login_blueprint
from controllers.logout_controller import logout_blueprint
from controllers.sign_up_controller import signup_blueprint

app = Flask(__name__, template_folder='views', static_folder='static')

app.config['SECRET_KEY'] = 'weather-dashboard-secret-key'

app.register_blueprint(index_blueprint)
app.register_blueprint(upload_blueprint)
app.register_blueprint(weather_blueprint)
app.register_blueprint(login_blueprint)
app.register_blueprint(logout_blueprint)
app.register_blueprint(signup_blueprint)

if __name__ == '__main__':
    app.run(debug=True)