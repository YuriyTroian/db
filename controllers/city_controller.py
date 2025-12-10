from flask import Blueprint, request, jsonify
from services.city_service import CityService
from dao.city_dao import CityDAO

city_bp = Blueprint('cities', __name__)

@city_bp.route("/", methods=["GET"])
def get_all():
    cities = CityService.get_all()
    return jsonify([c.to_dict() for c in cities])

@city_bp.route("/<int:id>", methods=["GET"])
def get_one(id):
    city = CityService.get_by_id(id)
    if not city:
        return jsonify({"error":"Not found"}), 404
    return jsonify(city.to_dict())

@city_bp.route("/", methods=["POST"])
def create():
    data = request.get_json()
    new_id = CityService.create(data)
    return jsonify({"id": new_id}), 201

@city_bp.route("/<int:id>", methods=["PUT"])
def update(id):
    data = request.get_json()
    CityService.update(id, data)
    return jsonify({"status": "updated"})

@city_bp.route("/<int:id>", methods=["DELETE"])
def delete(id):
    CityService.delete(id)
    return jsonify({"status": "deleted"})

@city_bp.route("/by-country/<int:country_id>", methods=["GET"])
def by_country(country_id):
    cities = CityService.get_by_country(country_id)
    return jsonify([c.to_dict() for c in cities])

@city_bp.route("/with_conditions", methods=["GET"])
def get_cities_with_conditions():
    cities = CityDAO.get_cities_with_weather_conditions()
    return jsonify(cities)

