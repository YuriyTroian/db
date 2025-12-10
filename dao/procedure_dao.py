from db.connection import get_connection
import mysql.connector


class ProcedureDAO:

    @staticmethod
    def insert_region(country_id, name):
        conn = get_connection()
        cursor = conn.cursor()
        # Виклик процедури 2.a
        # p_new_id - вихідний параметр, але mysql-connector обробляє це трохи інакше в callproc
        # Простіше використати fetchall після select, або args
        args = [country_id, name, 0]  # 0 - плейсхолдер для OUT параметра
        result_args = cursor.callproc('sp_insert_region', args)
        conn.commit()
        new_id = result_args[2]  # Отримуємо значення OUT параметра
        cursor.close()
        conn.close()
        return new_id

    @staticmethod
    def link_city_weather(city_name, weather_code):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.callproc('sp_link_city_weather_by_names', [city_name, weather_code])
            conn.commit()
            return True
        except Exception as e:
            print(e)
            return False
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def insert_package(country_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.callproc('sp_insert_10_regions_package', [country_id])
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def get_max_temp_proc(city_id):
        conn = get_connection()
        cursor = conn.cursor()
        # Процедура повертає SELECT, тому ми можемо ітеруватись по cursor.stored_results()
        cursor.callproc('sp_get_city_max_temp', [city_id])

        result = {}
        for res in cursor.stored_results():
            row = res.fetchone()
            if row:
                result = {"city_id": row[0], "name": row[1], "max_temp": row[2]}

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def run_dynamic_cursor():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.callproc('sp_cursor_dynamic_copy')

        tables = []
        for res in cursor.stored_results():
            row = res.fetchone()
            if row:
                tables = [row[0], row[1]]

        conn.commit()  # DDL всередині процедури, але commit не завадить
        cursor.close()
        conn.close()
        return tables

    @staticmethod
    def delete_region(id):
        conn = get_connection()
        cursor = conn.cursor()
        # Виконуємо звичайний SQL DELETE.
        # Це автоматично активує тригер trg_log_region_delete у MySQL.
        cursor.execute("DELETE FROM Regions WHERE id=%s", (id,))
        conn.commit()

        # Перевіряємо, чи було щось видалено
        rows_affected = cursor.rowcount

        cursor.close()
        conn.close()
        return rows_affected > 0

    @staticmethod
    def update_region(id, country_id, name):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE Regions SET country_id=%s, name=%s WHERE id=%s",
                (country_id, name, id)
            )
            conn.commit()

            # --- ДОДАНО ПЕРЕВІРКУ ---
            if cursor.rowcount == 0:
                # Якщо нічого не змінилось, то або ID немає, або дані ті самі.
                # Але для тесту тригера це важливо знати.
                print(f"Warning: No rows updated for id {id}")

        except mysql.connector.Error as err:
            raise err
        finally:
            cursor.close()
            conn.close()