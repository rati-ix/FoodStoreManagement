import os
import openpyxl
from database.db import connect_db

EXCEL_FILE = "uchet_kofeyni_ispravlennaya.xlsx"

# Названия из Excel, которые отличаются от названий в products
aliases = {
    "дошик": "доширак",
    "макси чай н": "макси чай"
}

workbook = openpyxl.load_workbook(EXCEL_FILE, data_only=True)
sheet = workbook["Продажи"]

connection = connect_db()
cursor = connection.cursor()

# Получаем ID товаров из базы данных
cursor.execute("SELECT product_id, product_name FROM products")
products = {}
for product_id, product_name in cursor.fetchall():
    products[product_name.strip().casefold()] = product_id

added = 0
skipped = 0

try:
    # В таблицах продаж сейчас 0 записей, но очищаем их перед повторным импортом
    cursor.execute("TRUNCATE TABLE sale_items, sales RESTART IDENTITY")

    for row in sheet.iter_rows(min_row=5, values_only=True):
        sale_date, name, quantity, payment, price, revenue = row[:6]

        if not any(value is not None for value in row):
            continue

        if sale_date is None or name is None or quantity is None or payment is None or price is None:
            skipped += 1
            continue
                
        name = str(name).strip().casefold()
        name = aliases.get(name, name)

        # Эти позиции не являются товарами из нашей таблицы products
        if name == "суши" or name not in products:
            skipped += 1
            continue

        if hasattr(sale_date, "date"):
            sale_date = sale_date.date()

        quantity = int(quantity)
        price = float(price)
        if revenue is None:
            revenue = quantity * price
        else:
            revenue = float(revenue)

        cursor.execute(
            "INSERT INTO sales (sale_date, payment_method, total_amount) "
            "VALUES (%s, %s, %s) RETURNING sale_id",
            (sale_date, str(payment).strip(), revenue)
        )
        sale_id = cursor.fetchone()[0]

        cursor.execute(
            "INSERT INTO sale_items (sale_id, product_id, quantity, sale_price) "
            "VALUES (%s, %s, %s, %s)",
            (sale_id, products[name], quantity, price)
        )
        added += 1

    connection.commit()
    print("Импорт завершён")
    print("Добавлено строк продаж:", added)
    print("Пропущено строк:", skipped)

except Exception as error:
    connection.rollback()
    print("Ошибка импорта:", error)

finally:
    cursor.close()
    connection.close()
    workbook.close()