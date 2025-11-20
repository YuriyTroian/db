from flask import Blueprint, request, jsonify
from services.country_service import CountryService

country_bp = Blueprint('countries', __name__)

@country_bp.route("/", methods=["GET"])
def get_all():
    countries = CountryService.get_all()
    return jsonify([c.to_dict() for c in countries])

@country_bp.route("/<int:id>", methods=["GET"])
def get_one(id):
    country = CountryService.get_by_id(id)
    if not country:
        return jsonify({"error":"Not found"}), 404
    return jsonify(country.to_dict())

@country_bp.route("/", methods=["POST"])
def create():
    data = request.get_json()
    new_id = CountryService.create(data)
    return jsonify({"id": new_id}), 201

@country_bp.route("/<int:id>", methods=["PUT"])
def update(id):
    data = request.get_json()
    CountryService.update(id, data)
    return jsonify({"status": "updated"})

@country_bp.route("/<int:id>", methods=["DELETE"])
def delete(id):
    CountryService.delete(id)
    return jsonify({"status": "deleted"})