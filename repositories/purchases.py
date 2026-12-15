from database.db import connect_db

def show_purchases():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM purchases
    """)

    purchases = cursor.fetchall()

    cursor.close()
    connection.close()

    return purchases


def search_purchase_by_date(date):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM purchases
        WHERE purchase_date = %s
    """, (date,))

    purchases = cursor.fetchall()

    cursor.close()
    connection.close()

    return purchases


def add_purchase(date):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO purchases (purchase_date, total_amount)
        VALUES (%s, %s)
    """, (date, 0))

    connection.commit()

    cursor.close()
    connection.close()


def add_product_to_purchase(purchase_id, product_id, quantity, purchase_price):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO purchase_items
            (purchase_id, product_id, quantity, purchase_price)
        VALUES (%s, %s, %s, %s)
    """, (purchase_id, product_id, quantity, purchase_price))

    cursor.execute("""
        UPDATE products
        SET quantity = quantity + %s
        WHERE product_id = %s
    """, (quantity, product_id))

    connection.commit()

    cursor.close()
    connection.close()


def show_purchase_items(purchase_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            purchase_items.purchase_item_id,
            purchase_items.purchase_id,
            products.product_name,
            purchase_items.quantity,
            purchase_items.purchase_price
        FROM purchase_items
        JOIN products
            ON purchase_items.product_id = products.product_id
        WHERE purchase_items.purchase_id = %s
""", (purchase_id,))

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return items


def search_purchase_by_product(product_name):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            purchase_items.purchase_id,
            products.product_name,
            purchase_items.quantity,
            purchase_items.purchase_price
        FROM purchase_items
        JOIN products
            ON purchase_items.product_id = products.product_id
        WHERE products.product_name ILIKE %s
    """, ('%' + product_name + '%',))

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return items


def update_purchase_total(purchase_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT SUM(quantity * purchase_price)
        FROM purchase_items
        WHERE purchase_id = %s
    """, (purchase_id,))

    total = cursor.fetchone()[0]

    cursor.execute("""
        UPDATE purchases
        SET total_amount = %s
        WHERE purchase_id = %s
    """, (total, purchase_id))

    connection.commit()

    cursor.close()
    connection.close()

    return total