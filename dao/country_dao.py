from db.connection import get_connection
from models.country import Country

class CountryDAO:

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, iso_code FROM Countries")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Country(*row) for row in rows]

    @staticmethod
    def get_by_id(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, iso_code FROM Countries WHERE id=%s", (id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return Country(*row) if row else None

    @staticmethod
    def insert(name, iso_code):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Countries (name, iso_code) VALUES (%s, %s)",
            (name, iso_code)
        )
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    @staticmethod
    def update(id, name, iso_code):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE Countries SET name=%s, iso_code=%s WHERE id=%s",
            (name, iso_code, id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Countries WHERE id=%s", (id,))
        conn.commit()
        cursor.close()
        conn.close()