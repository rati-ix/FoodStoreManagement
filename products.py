from db import connect_db


def show_products():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            product_id,
            product_name,
            category_id,
            cost_price,
            sale_price,
            unit,
            quantity,
            expiration_date
        FROM products
        ORDER BY product_id
    """)

    products = cursor.fetchall()

    for product in products:
        print(product)

    cursor.close()
    connection.close()



def add_product():
    product_name = input("ОРЕО: ")
    category_id = input("8: ")

    cost_price = input("Закупочная цена: ")
    sale_price = input("Цена продажи: ")
    unit = input("Единица измерения: ")
    quantity = input("Количество: ")

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO products
 (product_name, category_id, cost_price, sale_price, unit, quantity)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (product_name, category_id, cost_price, sale_price, unit, quantity))

    connection.commit()
    cursor.close()
    connection.close()

def search_product():
    name = input("Введите название товара: ")

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM products
        WHERE product_name ILIKE %s
    """, ('%' + name + "%",))

    products = cursor.fetchall()

    for product in products:
        print(product)

    cursor.close()
    connection.close()

# add_product()
# search_product()

def search_by_category():
    category_id = input("Введите ID категории: ")

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM products
        WHERE category_id = %s
    """, (category_id,))

    products = cursor.fetchall()

    for product in products:
        print(product)

    cursor.close()
    connection.close()

# search_by_category()

def show_expiration_dates():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
            SELECT product_name , expiration_date
            FROM products
        """)

    products = cursor.fetchall()

    for product in products:
            print(product)
    
    cursor.close()
    connection.close()

show_expiration_dates()

    