import psycopg2


def connect_db():
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="food_store_db",
        user="postgres",
        password="170707"
    )

    return connection


try:
    connection = connect_db()
    print("Database connected successfully!")
    connection.close()

except Exception as error:
    print("Connection error:", error)
