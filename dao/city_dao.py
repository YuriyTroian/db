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