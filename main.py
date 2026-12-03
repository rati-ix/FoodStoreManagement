from db import connect_db

print("Food Store Management System")

connection = connect_db()
cursor = connection.cursor()

cursor.execute("SELECT * FROM products")

products = cursor.fetchall()

for product in products:
    print(product)

cursor.close()
connection.close()