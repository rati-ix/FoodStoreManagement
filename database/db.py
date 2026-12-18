import psycopg2

DB_CONFIG = {
    "host": "localhost",
    "port": "5432",
    "database": "food_store_db",
    "user": "postgres",
    "password": "170707"
}


def connect_db():
    connection = psycopg2.connect(**DB_CONFIG)
    return connection


try:
    connection = connect_db()
    print("Database connected successfully!")
    connection.close()

except Exception as error:
    print("Connection error:", error)