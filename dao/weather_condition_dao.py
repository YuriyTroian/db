from db.connection import get_connection
from models.weather_condition import WeatherCondition

class WeatherConditionDAO:

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, code, description, icon_url FROM WeatherConditions")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return [WeatherCondition(*row) for row in rows]

    @staticmethod
    def get_by_id(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, code, description, icon_url FROM WeatherConditions WHERE id=%s", (id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return WeatherCondition(*row) if row else None

    @staticmethod
    def insert(code, description, icon_url=None):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO WeatherConditions (code, description, icon_url) VALUES (%s, %s, %s)",
            (code, description, icon_url)
        )
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    @staticmethod
    def update(id, code, description, icon_url):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE WeatherConditions SET code=%s, description=%s, icon_url=%s WHERE id=%s",
            (code, description, icon_url, id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM WeatherConditions WHERE id=%s", (id,))
        conn.commit()
        cursor.close()
        conn.close()