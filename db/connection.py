import mysql.connector
import os
from config import MYSQL_CONFIG


def get_connection():
    db_host = os.getenv('DB_HOST', 'localhost')
    if db_host == 'database':
        db_port = 3306
    elif os.getenv('DB_PORT'):
        db_port = int(os.getenv('DB_PORT'))
    else:
        db_port = 3306

    return mysql.connector.connect(
        host=db_host,
        user=os.getenv('DB_USER', MYSQL_CONFIG['user']),
        password=os.getenv('DB_PASSWORD', MYSQL_CONFIG['password']),
        database=os.getenv('DB_NAME', MYSQL_CONFIG['database']),
        port=db_port
    )