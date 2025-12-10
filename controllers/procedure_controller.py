from flask import Blueprint, request, jsonify
from dao.procedure_dao import ProcedureDAO
import mysql.connector
proc_bp = Blueprint('procedures', __name__)


# Завдання 2.a: Параметризована вставка
@proc_bp.route("/region", methods=["POST"])
def create_region():
    data = request.get_json()
    country_id = data.get("country_id")
    name = data.get("name")

    try:
        new_id = ProcedureDAO.insert_region(country_id, name)
        return jsonify({"message": "Region created via SP", "id": new_id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# Завдання 2.b: M:M вставка за іменами
@proc_bp.route("/link-weather", methods=["POST"])
def link_weather():
    data = request.get_json()
    city_name = data.get("city_name")
    weather_code = data.get("weather_code")

    success = ProcedureDAO.link_city_weather(city_name, weather_code)
    if success:
        return jsonify({"message": "Link created successfully"}), 201
    else:
        return jsonify({"error": "Failed to link. Check names."}), 400


# Завдання 2.c: Пакетна вставка
@proc_bp.route("/package-insert", methods=["POST"])
def package_insert():
    data = request.get_json()
    country_id = data.get("country_id")
    ProcedureDAO.insert_package(country_id)
    return jsonify({"message": "10 regions inserted"}), 201


# Завдання 2.d: Виклик функції через процедуру (Max Temp)
@proc_bp.route("/max-temp/<int:city_id>", methods=["GET"])
def get_max_temp(city_id):
    data = ProcedureDAO.get_max_temp_proc(city_id)
    return jsonify(data)


# Завдання 2.e: Курсор і динамічні таблиці
@proc_bp.route("/dynamic-copy", methods=["POST"])
def dynamic_copy():
    tables = ProcedureDAO.run_dynamic_cursor()
    return jsonify({"message": "Dynamic copy executed", "created_tables": tables})

@proc_bp.route("/region/<int:id>", methods=["DELETE"])
def delete_region(id):
    success = ProcedureDAO.delete_region(id)
    if success:
        return jsonify({"message": "Region deleted. Check 'Logs' table for the record."}), 200
    else:
        return jsonify({"error": "Region not found"}), 404


@proc_bp.route("/region/<int:id>", methods=["PUT"])
def update_region(id):
    """
    Тестуємо тригер заборони модифікації.
    """
    data = request.get_json()
    country_id = data.get("country_id")
    name = data.get("name")

    try:
        ProcedureDAO.update_region(id, country_id, name)
        return jsonify({"message": "Region updated successfully"}), 200
    except mysql.connector.Error as e:
        # Якщо тригер заблокує (код 1644), ми повернемо помилку тут
        return jsonify({"error": str(e)}), 400