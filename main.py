import streamlit as st

from repositories.products import show_products

from repositories.purchases import (
    show_purchases,
    search_purchase_by_date,
    add_purchase,
    add_product_to_purchase,
    show_purchase_items,
    search_purchase_by_product,
    update_purchase_total
)


st.set_page_config(
    page_title="Food Store Management System",
    page_icon="🍔",
    layout="wide"
)

st.title("Food Store Management System")
st.subheader("Управление магазином")


menu = st.sidebar.selectbox(
    "Выберите раздел",
    ["Главная", "Товары", "Закупки"]
)


if menu == "Главная":
    st.write("Система управления продовольственным магазином.")


elif menu == "Товары":
    st.header("Товары")

    if st.button("Показать товары"):
        products = show_products()
        st.dataframe(products, use_container_width=True)


elif menu == "Закупки":
    st.header("Закупки")

    action = st.selectbox(
        "Выберите действие",
        [
            "Показать закупки",
            "Найти закупку по дате",
            "Создать закупку",
            "Добавить товар в закупку",
            "Показать товары закупки",
            "Найти закупки по товару",
            "Рассчитать стоимость закупки"
        ]
    )

    if action == "Показать закупки":
        if st.button("Показать"):
            st.dataframe(show_purchases())

    elif action == "Найти закупку по дате":
        date = st.date_input("Дата закупки")
        if st.button("Найти"):
            st.dataframe(search_purchase_by_date(date))

    elif action == "Создать закупку":
        date = st.date_input("Дата поставки")
        if st.button("Создать"):
            add_purchase(date)
            st.success("Закупка создана!")

    elif action == "Добавить товар в закупку":
        purchase_id = st.number_input("ID закупки", min_value=1, step=1)
        product_id = st.number_input("ID товара", min_value=1, step=1)
        quantity = st.number_input("Количество", min_value=1, step=1)
        price = st.number_input("Закупочная цена", min_value=0.01)

        if st.button("Добавить товар"):
            add_product_to_purchase(
                purchase_id, product_id, quantity, price
            )
            st.success("Товар добавлен!")

    elif action == "Показать товары закупки":
        purchase_id = st.number_input("ID закупки", min_value=1, step=1)

        if st.button("Показать товары"):
            st.dataframe(
                show_purchase_items(purchase_id),
                column_config={
                    "Название товара": "Название товара",
                    "Количество": "Количество",
                    "Закупочная цена": "Закупочная цена (₸)"
                },
                hide_index=True
            )

    elif action == "Найти закупки по товару":
        name = st.text_input("Название товара")
        if st.button("Найти товар"):
            st.dataframe(search_purchase_by_product(name))

    elif action == "Рассчитать стоимость закупки":
        purchase_id = st.number_input("ID закупки", min_value=1, step=1)

        if st.button("Рассчитать"):
            total = update_purchase_total(purchase_id)
            st.success(f"Общая стоимость: {total}")
