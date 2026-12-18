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

    try:
        cursor.execute("""
            SELECT purchase_id
            FROM purchases
            WHERE purchase_id = %s
        """, (purchase_id,))

        if cursor.fetchone() is None:
            return "purchase_not_found"

        cursor.execute("""
            SELECT product_id
            FROM products
            WHERE product_id = %s
        """, (product_id,))

        if cursor.fetchone() is None:
            return "product_not_found"

        cursor.execute("""
            INSERT INTO purchase_items
                (purchase_id, product_id, quantity, purchase_price)
            VALUES (%s, %s, %s, %s)
        """, (purchase_id, product_id, quantity, purchase_price))

        cursor.execute("""
            UPDATE products
            SET quantity = COALESCE(quantity, 0) + %s
            WHERE product_id = %s
        """, (quantity, product_id))

        connection.commit()
        return "success"

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def show_purchase_items(purchase_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            products.product_name AS "Название товара",
            purchase_items.quantity AS "Количество",
            purchase_items.purchase_price AS "Закупочная цена"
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

def show_purchase_details():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            purchases.purchase_id,
            purchases.purchase_date,
            products.product_name,
            purchase_items.quantity,
            purchase_items.purchase_price,
            purchase_items.quantity * purchase_items.purchase_price AS total
        FROM purchases
        JOIN purchase_items
            ON purchases.purchase_id = purchase_items.purchase_id
        JOIN products
            ON purchase_items.product_id = products.product_id
        ORDER BY purchases.purchase_id
    """)

    details = cursor.fetchall()

    cursor.close()
    connection.close()

    return details

def delete_product_from_purchase(purchase_item_id):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT product_id, quantity, purchase_id
            FROM purchase_items
            WHERE purchase_item_id = %s
        """, (purchase_item_id,))

        item = cursor.fetchone()

        if item is None:
            return False

        product_id, quantity, purchase_id = item

        cursor.execute("""
            DELETE FROM purchase_items
            WHERE purchase_item_id = %s
        """, (purchase_item_id,))

        cursor.execute("""
            UPDATE products
            SET quantity = quantity - %s
            WHERE product_id = %s
        """, (quantity, product_id))

        cursor.execute("""
            UPDATE purchases
            SET total_amount = (
                SELECT COALESCE(SUM(quantity * purchase_price), 0)
                FROM purchase_items
                WHERE purchase_id = %s
            )
            WHERE purchase_id = %s
        """, (purchase_id, purchase_id))

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def show_purchase_items_for_delete(purchase_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            purchase_items.purchase_item_id,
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