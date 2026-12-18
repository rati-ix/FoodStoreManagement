import streamlit as st
import pandas as pd
import os

from repositories.products import (
    show_products,
    add_product,
    delete_product
)
from database.db import connect_db

from services.backup_service import create_backup

from repositories.purchases import (
    show_purchases,
    search_purchase_by_date,
    add_purchase,
    add_product_to_purchase,
    show_purchase_items,
    search_purchase_by_product,
    update_purchase_total,
    show_purchase_details,
    delete_product_from_purchase,
    show_purchase_items_for_delete
)


# --------------------------------------------------
# НАСТРОЙКИ СТРАНИЦЫ
# --------------------------------------------------

st.set_page_config(
    page_title="Food Store | Управление магазином",
    page_icon="🍔",
    layout="wide"
)


# --------------------------------------------------
# ПЕРЕКЛЮЧЕНИЕ СТРАНИЦ
# --------------------------------------------------

def go_to_products():
    st.session_state.menu = "Товары"


def go_to_purchases():
    st.session_state.menu = "Закупки"


# --------------------------------------------------
# ПОЛУЧЕНИЕ КАТЕГОРИЙ
# --------------------------------------------------

def show_categories():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category_id, category_name
        FROM categories
        ORDER BY category_id
    """)

    categories = cursor.fetchall()

    cursor.close()
    connection.close()

    return categories


# --------------------------------------------------
# ДИЗАЙН
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 90% 0%, rgba(190, 145, 101, .13), transparent 28%),
        #F5F0E8;
    color: #30251F;
}

.block-container {
    max-width: 1500px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

[data-testid="stHeader"] {
    background: transparent !important;
    height: 0 !important;
}

#MainMenu, footer {
    visibility: hidden;
}

[data-testid="stSidebarCollapsedControl"] button svg,
[data-testid="stSidebarCollapsedControl"] button svg * {
    color: #493326 !important;
    stroke: #493326 !important;
    fill: none !important;
}

[data-testid="stSidebarCollapsedControl"] button {
    background-color: #DCCDBD !important;
    border: 1px solid #DCCDBD !important;
    border-radius: 8px !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] svg * {
    color: #FFFFFF !important;
    stroke: #FFFFFF !important;
    fill: none !important;
}

[data-testid="stSidebar"] button[data-testid="stSidebarCollapseButton"] svg {
    color: #FFFFFF !important;
    stroke: #FFFFFF !important;
}

[data-testid="stSidebar"] button[data-testid="stSidebarCollapseButton"] svg path {
    stroke: currentColor !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        165deg,
        #30221B 0%,
        #493326 55%,
        #63452F 100%
    );
}

[data-testid="stSidebar"] * {
    color: #FFF9F1;
}

[data-testid="stSidebar"] [data-baseweb="radio"] label {
    background: rgba(255,255,255,.055);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 12px;
    padding: 10px 13px;
    margin: 5px 0;
    transition: .2s ease;
}

[data-testid="stSidebar"] [data-baseweb="radio"] label:hover {
    background: rgba(255,255,255,.14);
}

[data-testid="stSidebar"] [data-baseweb="radio"] label p {
    color: #FFF9F1 !important;
    font-weight: 700;
}

h1, h2, h3 {
    color: #30251F !important;
    letter-spacing: -.45px;
}

h1 {
    font-size: 2.35rem !important;
    font-weight: 800 !important;
}

h2, h3 {
    font-weight: 750 !important;
}

p, label, [data-testid="stCaptionContainer"] {
    color: #75675D;
}

.stButton > button {
    background: linear-gradient(
        135deg,
        #A9683D 0%,
        #70452D 100%
    ) !important;

    color: #FFFFFF !important;
    border: 1px solid #70452D !important;
    border-radius: 12px !important;
    min-height: 46px;
    font-weight: 750 !important;

    box-shadow: 0 5px 13px rgba(75, 47, 29, .17);
    transition: all .2s ease;
}

.stButton > button p,
.stButton > button span,
.stButton > button div {
    color: #FFFFFF !important;
    font-weight: 750 !important;
}

.stButton > button:hover {
    background: linear-gradient(
        135deg,
        #805033 0%,
        #4A3022 100%
    ) !important;

    border-color: #4A3022 !important;
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(75, 47, 29, .23);
}

.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background: #FFFFFF !important;
    color: #30251F !important;
    border: 1px solid #DCCDBD !important;
    border-radius: 11px !important;
}

[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border: 1px solid #DCCDBD !important;
    border-radius: 11px !important;
}

[data-baseweb="select"] * {
    color: #30251F !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E2D6C9;
    border-radius: 14px;
    overflow: hidden;
    background: #FFFFFF;
}

.dashboard-card {
    background: linear-gradient(
        145deg,
        #FFFFFF 0%,
        #FBF7F1 100%
    );

    border: 1px solid #E8DCCF;
    border-radius: 18px;
    padding: 21px 22px;
    min-height: 150px;

    box-shadow: 0 7px 22px rgba(65, 45, 30, .065);
    transition: .2s ease;
}

.dashboard-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 11px 26px rgba(65, 45, 30, .11);
}

.card-icon {
    font-size: 27px;
    margin-bottom: 13px;
}

.card-label {
    color: #79695D;
    font-size: 12px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .8px;
}

.card-number {
    color: #38271E;
    font-size: 30px;
    font-weight: 850;
    margin-top: 5px;
}

.card-note {
    color: #928174;
    font-size: 12px;
    margin-top: 3px;
}

.hero {
    position: relative;
    overflow: hidden;

    background: linear-gradient(
        112deg,
        #33231B 0%,
        #684832 62%,
        #9A6946 100%
    );

    border-radius: 23px;
    padding: 34px 36px;
    color: #FFFFFF;
    margin-bottom: 27px;

    box-shadow: 0 13px 32px rgba(55, 38, 26, .18);
}

.hero-eyebrow {
    color: #E7C9AD;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2.4px;
    margin-bottom: 10px;
}

.hero h2 {
    color: #FFFFFF !important;
    font-size: 29px !important;
    margin: 0 0 8px 0;
}

.hero p {
    color: #F1E4D8 !important;
    margin: 0;
    font-size: 14px;
}

.info-panel {
    background: linear-gradient(
        145deg,
        #FFFFFF,
        #FBF7F1
    );

    border: 1px solid #E6D9CB;
    border-radius: 18px;
    padding: 21px;
    min-height: 145px;
    margin-bottom: 10px;

    box-shadow: 0 6px 18px rgba(65, 45, 30, .055);
}

.info-panel h3 {
    margin: 7px 0 5px 0;
    color: #38271E !important;
    font-size: 19px;
}

.info-panel p {
    margin: 0;
    color: #79695D !important;
    font-size: 13px;
}

div[data-testid="stAlert"] {
    border-radius: 13px;
}

hr {
    border-color: #E4D9CC !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# БОКОВОЕ МЕНЮ
# --------------------------------------------------

st.html("""
<div style="
    padding: 20px 8px 22px;
    text-align: center;
">

    <div style="font-size: 49px;">
        🍔
    </div>

    <div style="
        font-size: 22px;
        font-weight: 850;
        color: #FFFFFF;
        letter-spacing: 1px;
    ">
        FOOD STORE
    </div>

    <div style="
        font-size: 10px;
        letter-spacing: 2.4px;
        color: #E2C7AF;
        margin-top: 4px;
    ">
        MANAGEMENT SYSTEM
    </div>

</div>
""")

st.sidebar.divider()

st.sidebar.markdown(
    "<div style='font-size:10px; color:#D8BFA8; "
    "font-weight:800; letter-spacing:1.8px; padding:5px 0 9px;'>"
    "НАВИГАЦИЯ</div>",
    unsafe_allow_html=True
)

if "menu" not in st.session_state:
    st.session_state.menu = "Главная"

menu = st.sidebar.radio(
    "Разделы",
   ["Главная", "Товары", "Закупки"],
    key="menu",
    label_visibility="collapsed"
)



st.sidebar.divider()

st.html("""
<div style="
    padding: 12px 5px;
    color: #D8C4B1;
    font-size: 11px;
    line-height: 1.6;
">

    <div style="
        font-weight: 800;
        color: #F7EBDD;
        margin-bottom: 4px;
    ">
        FOOD STORE SYSTEM
    </div>

    Учёт товаров, остатков и закупок магазина.

    <div style="
        margin-top: 15px;
        color: #BFA58E;
    ">
        ● Система управления
    </div>

</div>
""")


# --------------------------------------------------
# ГЛАВНАЯ СТРАНИЦА
# --------------------------------------------------

if menu == "Главная":

    st.html("""
    <div class="hero">

        <div class="hero-eyebrow">
            ПАНЕЛЬ УПРАВЛЕНИЯ
        </div>

        <h2>
            Добро пожаловать в Food Store
        </h2>

        <p>
            Вся информация о товарах и закупках вашего магазина — в одном месте.
        </p>

    </div>
    """)
    


    st.subheader("Обзор магазина")

    st.caption(
        "Актуальные показатели на основе данных базы данных."
    )

    products = show_products()
    purchases = show_purchases()

    product_count = len(products)
    stock_count = 0

    for product in products:
        if product[6] is not None:
            stock_count += product[6]

    purchase_count = len(purchases)
    purchase_sum = 0

    for purchase in purchases:
        if purchase[3] is not None:
            purchase_sum += purchase[3]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.html(f"""
        <div class="dashboard-card">
            <div class="card-icon">📦</div>
            <div class="card-label">Товаров в каталоге</div>
            <div class="card-number">{product_count}</div>
            <div class="card-note">Позиций в базе данных</div>
        </div>
        """)

    with col2:
        st.html(f"""
        <div class="dashboard-card">
            <div class="card-icon">🏬</div>
            <div class="card-label">Остаток товаров</div>
            <div class="card-number">{stock_count}</div>
            <div class="card-note">Суммарное количество</div>
        </div>
        """)

    with col3:
        st.html(f"""
        <div class="dashboard-card">
            <div class="card-icon">🛒</div>
            <div class="card-label">Закупок</div>
            <div class="card-number">{purchase_count}</div>
            <div class="card-note">Всего записей о закупках</div>
        </div>
        """)

    with col4:
        st.html(f"""
        <div class="dashboard-card">
            <div class="card-icon">💰</div>
            <div class="card-label">Сумма закупок</div>
            <div class="card-number">{purchase_sum:,.0f} ₸</div>
            <div class="card-note">По сохранённым суммам</div>
        </div>
        """)

    st.write("")
    st.subheader("Быстрый доступ")

    st.caption(
        "Переходите к нужному разделу одним нажатием."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.html("""
        <div class="info-panel">
            <div style="font-size:31px;">📦</div>
            <h3>Товары</h3>
            <p>Просмотр ассортимента, цен и остатков магазина.</p>
        </div>
        """)

        st.button(
            "Открыть товары →",
            key="go_products",
            use_container_width=True,
            on_click=go_to_products
        )

    with col2:

        st.html("""
        <div class="info-panel">
            <div style="font-size:31px;">🛒</div>
            <h3>Закупки</h3>
            <p>Создание закупок и управление поступлением товаров.</p>
        </div>
        """)

        st.button(
            "Открыть закупки →",
            key="go_purchases",
            use_container_width=True,
            on_click=go_to_purchases
        )


    st.divider()

    st.subheader("Резервное копирование")

    st.write("Создайте резервную копию базы данных магазина.")

    if st.button("Создать резервную копию"):

        try:
            backup_path = create_backup()

            with open(backup_path, "rb") as file:
                backup_data = file.read()

            st.success("Резервная копия успешно создана!")

            st.download_button(
                label="Скачать резервную копию",
                data=backup_data,
                file_name=os.path.basename(backup_path),
                mime="application/octet-stream"
            )

        except Exception as error:
            st.error(f"Ошибка создания копии: {error}")

# --------------------------------------------------
# ТОВАРЫ
# --------------------------------------------------

elif menu == "Товары":

    st.title("📦 Товары")

    st.caption(
        "Ассортимент, цены и информация об остатках магазина."
    )

    st.divider()

    st.subheader("➕ Добавить новый товар")

    try:
        categories = show_categories()
    except Exception as error:
        st.error(f"Не удалось загрузить категории: {error}")
        categories = []

    if categories:

        category_options = {
            category[1]: category[0]
            for category in categories
        }

        with st.form("add_product_form"):

            product_name = st.text_input(
                "Название товара"
            )

            category_name = st.selectbox(
                "Категория товара",
                list(category_options.keys())
            )

            cost_price = st.number_input(
                "Закупочная цена (₸)",
                min_value=0.0,
                step=10.0
            )

            sale_price = st.number_input(
                "Цена продажи (₸)",
                min_value=0.0,
                step=10.0
            )

            unit = st.text_input(
                "Единица измерения",
                placeholder="Например: шт."
            )

            quantity = st.number_input(
                "Количество",
                min_value=0,
                step=1
            )

            submitted = st.form_submit_button(
                "Добавить товар",
                use_container_width=True
            )

            if submitted:

                if not product_name.strip():
                    st.error("Введите название товара.")

                elif not unit.strip():
                    st.error("Введите единицу измерения.")

                elif sale_price < cost_price:
                    st.error(
                        "Цена продажи не должна быть ниже закупочной цены."
                    )

                else:

                    try:
                        add_product(
                            product_name.strip(),
                            category_options[category_name],
                            cost_price,
                            sale_price,
                            unit.strip(),
                            int(quantity)
                        )

                        st.success("Товар успешно добавлен!")
                        st.rerun()

                    except Exception as error:
                        st.error(f"Не удалось добавить товар: {error}")

    else:
        st.warning(
            "В таблице categories пока нет категорий."
        )

    st.divider()

    st.subheader("📋 Список товаров")

    try:
        products = show_products()

        if products:

            products_table = pd.DataFrame(
                products,
                columns=[
                    "ID",
                    "Название товара",
                    "Категория",
                    "Закупочная цена",
                    "Цена продажи",
                    "Единица измерения",
                    "Количество",
                    "Срок годности"
                ]
            )

            st.dataframe(
                products_table,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Закупочная цена": st.column_config.NumberColumn(
                        "Закупочная цена (₸)",
                        format="%.2f"
                    ),
                    "Цена продажи": st.column_config.NumberColumn(
                        "Цена продажи (₸)",
                        format="%.2f"
                    )
                }
            )


            st.divider()
            st.subheader("🗑️ Удалить товар")

            product_options = {
                f"{product[0]} — {product[1]}": product[0]
                for product in products
            }

            selected_product = st.selectbox(
                "Выберите товар",
                list(product_options.keys())
            )

            if st.button("Удалить выбранный товар",
                         use_container_width=True):

                try:
                    result = delete_product(
                        product_options[selected_product]
                    )

                    if result == "deleted":
                        st.success("Товар успешно удалён!")
                        st.rerun()

                    elif result == "used":
                        st.warning(
                            "Нельзя удалить товар: он используется "
                            "в закупках или продажах."
                        )

                    else:
                        st.error("Товар не найден.")

                except Exception as error:
                    st.error(f"Ошибка удаления: {error}")


        else:
            st.info("В базе данных пока нет товаров.")

    except Exception as error:
        st.error(f"Не удалось загрузить товары: {error}")


# --------------------------------------------------
# ЗАКУПКИ
# --------------------------------------------------

elif menu == "Закупки":

    st.title("🛒 Закупки")

    st.caption(
        "Создание, поиск и управление закупками магазина."
    )

    st.divider()

    action = st.selectbox(
        "Выберите действие",
        [
            "Показать закупки",
            "Найти закупку по дате",
            "Создать закупку",
            "Добавить товар в закупку",
            "Показать товары закупки",
            "Найти закупки по товару",
            "Рассчитать стоимость закупки",
            "Подробная информация о закупках",
            "Удалить товар из закупки"
        ]
    )

    st.divider()

    # ПОКАЗАТЬ ЗАКУПКИ

    if action == "Показать закупки":

        st.subheader("📋 Список закупок")

        if st.button("Показать закупки", use_container_width=True):

            purchases = show_purchases()

            purchases_table = pd.DataFrame(
                purchases,
                columns=[
                    "ID закупки",
                    "ID поставщика",
                    "Дата закупки",
                    "Общая стоимость"
                ]
            )

            st.dataframe(
                purchases_table,
                use_container_width=True,
                hide_index=True
            )

    # ПОИСК ПО ДАТЕ

    elif action == "Найти закупку по дате":

        st.subheader("🔎 Поиск закупки по дате")

        date = st.date_input("Дата закупки")

        if st.button("Найти закупку", use_container_width=True):

            purchases = search_purchase_by_date(date)

            if purchases:

                st.dataframe(
                    pd.DataFrame(
                        purchases,
                        columns=[
                            "ID закупки",
                            "ID поставщика",
                            "Дата закупки",
                            "Общая стоимость"
                        ]
                    ),
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.info("Закупки за выбранную дату не найдены.")

    # СОЗДАТЬ ЗАКУПКУ

    elif action == "Создать закупку":

        st.subheader("➕ Создание закупки")

        date = st.date_input("Дата поставки")

        if st.button("Создать закупку", use_container_width=True):

            add_purchase(date)

            st.success("Закупка успешно создана!")


    # ДОБАВИТЬ ТОВАР В ЗАКУПКУ

    elif action == "Добавить товар в закупку":

        st.subheader("📦 Добавление товара в закупку")

        purchase_id = st.number_input(
            "ID закупки",
            min_value=1,
            step=1
        )

        product_id = st.number_input(
            "ID товара",
            min_value=1,
            step=1
        )

        quantity = st.number_input(
            "Количество",
            min_value=1,
            step=1
        )

        price = st.number_input(
            "Закупочная цена за единицу (₸)",
            min_value=0.01
        )

        if st.button("Добавить товар", use_container_width=True):

            try:
                result = add_product_to_purchase(
                    int(purchase_id),
                    int(product_id),
                    int(quantity),
                    price
                )

                if result == "success":
                    st.success("Товар успешно добавлен в закупку!")

                elif result == "product_not_found":
                    st.error("Товар с таким ID не существует.")

                elif result == "purchase_not_found":
                    st.error("Закупка с таким ID не существует.")

            except Exception as error:
                st.error(f"Не удалось добавить товар: {error}")


    # ПОКАЗАТЬ ТОВАРЫ ЗАКУПКИ

    elif action == "Показать товары закупки":

        st.subheader("📋 Состав закупки")

        purchase_id = st.number_input(
            "ID закупки",
            min_value=1,
            step=1
        )

        if st.button("Показать товары", use_container_width=True):

            items = show_purchase_items(purchase_id)

            if items:

                st.dataframe(
                    pd.DataFrame(
                        items,
                        columns=[
                            "Название товара",
                            "Количество",
                            "Закупочная цена"
                        ]
                    ),
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "Закупочная цена": st.column_config.NumberColumn(
                            "Закупочная цена (₸)",
                            format="%.2f"
                        )
                    }
                )

            else:
                st.info("В этой закупке пока нет товаров.")

    # ПОИСК ЗАКУПОК ПО ТОВАРУ

    elif action == "Найти закупки по товару":

        st.subheader("🔎 Поиск товара в закупках")

        name = st.text_input("Введите название товара")

        if st.button("Найти товар", use_container_width=True):

            items = search_purchase_by_product(name)

            if items:

                st.dataframe(
                    pd.DataFrame(
                        items,
                        columns=[
                            "ID закупки",
                            "Название товара",
                            "Количество",
                            "Закупочная цена"
                        ]
                    ),
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.info("Такой товар в закупках не найден.")

    # РАССЧИТАТЬ СТОИМОСТЬ

    elif action == "Рассчитать стоимость закупки":

        st.subheader("💰 Расчёт стоимости закупки")

        purchase_id = st.number_input(
            "ID закупки",
            min_value=1,
            step=1
        )

        if st.button("Рассчитать стоимость", use_container_width=True):

            total = update_purchase_total(purchase_id)

            if total is not None:
                st.success(
                    f"Общая стоимость закупки: {total} ₸"
                )
            else:
                st.info("В закупке пока нет товаров.")

    # ПОДРОБНАЯ ИНФОРМАЦИЯ

    elif action == "Подробная информация о закупках":

        st.subheader("📊 Подробная информация о закупках")

        if st.button("Показать подробности", use_container_width=True):

            details = show_purchase_details()

            if details:

                st.dataframe(
                    pd.DataFrame(
                        details,
                        columns=[
                            "ID закупки",
                            "Дата закупки",
                            "Название товара",
                            "Количество",
                            "Закупочная цена",
                            "Сумма позиции"
                        ]
                    ),
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.info(
                    "Подробная информация о закупках пока отсутствует."
                )

    # УДАЛИТЬ ТОВАР ИЗ ЗАКУПКИ

    elif action == "Удалить товар из закупки":

        st.subheader("🗑️ Удаление товара из закупки")

        purchases = show_purchases()

        if not purchases:
            st.info("Закупок пока нет.")

        else:
            purchase_options = {
                f"Закупка №{purchase[0]}": purchase[0]
                for purchase in purchases
            }

            selected_purchase = st.selectbox(
                "Выберите закупку",
                list(purchase_options.keys())
            )

            purchase_id = purchase_options[selected_purchase]

            items = show_purchase_items_for_delete(purchase_id)

            if not items:
                st.info("В этой закупке нет товаров.")

            else:
                item_options = {
                    f"{item[1]} | Количество: {item[2]} | Цена: {item[3]} ₸": item[0]
                    for item in items
                }

                selected_item = st.selectbox(
                    "Выберите товар для удаления",
                    list(item_options.keys())
                )

                if st.button("Удалить товар", use_container_width=True):

                    result = delete_product_from_purchase(
                        item_options[selected_item]
                    )

                    if result:
                        st.session_state["purchase_delete_success"] = True
                        st.rerun()

        if st.session_state.get("purchase_delete_success"):
            st.success("Товар успешно удалён из закупки!")
            st.session_state["purchase_delete_success"] = False