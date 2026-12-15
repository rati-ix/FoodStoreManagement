from repositories.purchases import (
    show_purchases,
    search_purchase_by_date,
    add_purchase,
    add_product_to_purchase,
    show_purchase_items,
    search_purchase_by_product,
    update_purchase_total
)


def display_purchases():
    purchases = show_purchases()

    for purchase in purchases:
        print(purchase)


def search_purchase_service():
    date = input("Введите дату покупки (ГГГГ-ММ-ДД): ")
    purchases = search_purchase_by_date(date)

    for purchase in purchases:
        print(purchase)


def create_purchase():
    date = input("Введите дату поставки (ГГГГ-ММ-ДД): ")
    add_purchase(date)
    print("Покупка успешно добавлена!")


def add_product_service():
    purchase_id = int(input("Введите ID закупки: "))
    product_id = int(input("Введите ID товара: "))
    quantity = int(input("Введите количество товара: "))
    purchase_price = float(input("Введите закупочную цену товара: "))

    add_product_to_purchase(
        purchase_id,
        product_id,
        quantity,
        purchase_price
    )

    print("Товар успешно добавлен!")


def display_purchase_items():
    purchase_id = int(input("Введите ID закупки: "))
    items = show_purchase_items(purchase_id)

    for item in items:
        print(item)


def search_product_in_purchases():
    product_name = input("Введите название товара: ")
    items = search_purchase_by_product(product_name)

    for item in items:
        print(item)


def calculate_purchase_total():
    purchase_id = int(input("Введите ID закупки: "))
    total = update_purchase_total(purchase_id)

    print("Общая стоимость закупки:", total)