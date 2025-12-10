from flask import Flask
from flask_cors import CORS
from controllers.country_controller import country_bp
from controllers.city_controller import city_bp
from controllers.weather_condition_controller import weather_condition_bp


app = Flask(__name__)
CORS(app)




app.register_blueprint(country_bp, url_prefix="/countries")
app.register_blueprint(city_bp, url_prefix="/cities")
app.register_blueprint(weather_condition_bp, url_prefix="/weather-conditions")

if __name__ == "__main__":
    app.run(debug=True, port=5000)