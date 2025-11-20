from flask import Blueprint, request, jsonify
from services.weather_condition_service import WeatherConditionService

weather_condition_bp = Blueprint('weather_conditions', __name__)

@weather_condition_bp.route("/", methods=["GET"])
def get_all():
    items = WeatherConditionService.get_all()
    return jsonify([i.to_dict() for i in items])

@weather_condition_bp.route("/<int:id>", methods=["GET"])
def get_one(id):
    item = WeatherConditionService.get_by_id(id)
    if not item:
        return jsonify({"error":"Not found"}), 404
    return jsonify(item.to_dict())

@weather_condition_bp.route("/", methods=["POST"])
def create():
    data = request.get_json()
    new_id = WeatherConditionService.create(data)
    return jsonify({"id": new_id}), 201

@weather_condition_bp.route("/<int:id>", methods=["PUT"])
def update(id):
    data = request.get_json()
    WeatherConditionService.update(id, data)
    return jsonify({"status": "updated"})

@weather_condition_bp.route("/<int:id>", methods=["DELETE"])
def delete(id):
    WeatherConditionService.delete(id)
    return jsonify({"status": "deleted"})