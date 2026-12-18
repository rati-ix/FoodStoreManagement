from database.db import connect_db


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

    cursor.close()
    connection.close()

    return products

def add_product(product_name, category_id, cost_price, sale_price, unit, quantity):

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

# show_expiration_dates()


def delete_product(product_id):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT product_name
            FROM products
            WHERE product_id = %s
        """, (product_id,))

        product = cursor.fetchone()

        if product is None:
            return "not_found"

        cursor.execute("""
            SELECT EXISTS (
                SELECT 1
                FROM purchase_items
                WHERE product_id = %s
            )
        """, (product_id,))

        in_purchases = cursor.fetchone()[0]

        cursor.execute("""
            SELECT EXISTS (
                SELECT 1
                FROM sale_items
                WHERE product_id = %s
            )
        """, (product_id,))

        in_sales = cursor.fetchone()[0]

        if in_purchases or in_sales:
            return "used"

        cursor.execute("""
            DELETE FROM products
            WHERE product_id = %s
        """, (product_id,))

        connection.commit()

        return "deleted"

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
