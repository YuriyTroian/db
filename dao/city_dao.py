from db.connection import get_connection
from models.city import City

class CityDAO:

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, country_id, name, is_coastal FROM Cities")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return [City(*row) for row in rows]

    @staticmethod
    def get_by_id(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, country_id, name, is_coastal FROM Cities WHERE id=%s", (id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return City(*row) if row else None

    @staticmethod
    def insert(country_id, name, is_coastal):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Cities (country_id, name, is_coastal) VALUES (%s, %s, %s)",
            (country_id, name, is_coastal)
        )
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    @staticmethod
    def update(id, country_id, name, is_coastal):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE Cities SET country_id=%s, name=%s, is_coastal=%s WHERE id=%s",
            (country_id, name, is_coastal, id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Cities WHERE id=%s", (id,))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def get_by_country(country_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, country_id, name, is_coastal FROM Cities WHERE country_id=%s", (country_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return [City(*row) for row in rows]

    @staticmethod
    def get_cities_with_weather_conditions():
        conn = get_connection()


        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT 
                c.id AS city_id,
                c.name AS city_name,
                wc.id AS condition_id,
                wc.code,
                wc.description,
                wc.icon_url
            FROM Cities c
            LEFT JOIN CityWeatherCondition cwc ON c.id = cwc.city_id
            LEFT JOIN WeatherConditions wc ON cwc.condition_id = wc.id
            ORDER BY c.id;
        """)

        rows = cursor.fetchall()

        result = {}

        for row in rows:
            city_id = row["city_id"]

            # якщо міста ще нема – створити
            if city_id not in result:
                result[city_id] = {
                    "city_id": city_id,
                    "city_name": row["city_name"],
                    "weather_conditions": []
                }

            # якщо в міста немає умов → null → не додаємо
            if row["condition_id"] is not None:
                result[city_id]["weather_conditions"].append({
                    "condition_id": row["condition_id"],
                    "code": row["code"],
                    "description": row["description"],
                    "icon_url": row["icon_url"]
                })

        return list(result.values())