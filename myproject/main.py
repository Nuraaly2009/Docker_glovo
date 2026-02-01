"""
Django data population script for booking_app

Save this file as: main.py (in the root of your project, same level as manage.py)

Run with: python main.py
"""

import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from glovo_app.models import (
    UserProfile, Category, Store, Contact, Address,
    StoreMenu, Product, Order, CourierProduct, Review
)
from django.contrib.auth.hashers import make_password


def clear_data():
    """Clear all existing data"""
    print('Очистка существующих данных...')
    Review.objects.all().delete()
    CourierProduct.objects.all().delete()
    Order.objects.all().delete()
    Product.objects.all().delete()
    StoreMenu.objects.all().delete()
    Address.objects.all().delete()
    Contact.objects.all().delete()
    Store.objects.all().delete()
    Category.objects.all().delete()
    UserProfile.objects.all().delete()
    print('✓ Данные очищены')


def create_users():
    """Create clients, owners, and couriers"""
    print('Создание пользователей...')

    # Clients
    clients_data = [
        {'username': 'aibek_client', 'first_name': 'Айбек', 'last_name': 'Токтомушев', 'email': 'aibek@mail.ru',
         'phone': '+996555123456'},
        {'username': 'aigul_client', 'first_name': 'Айгуль', 'last_name': 'Сатывалдиева', 'email': 'aigul@mail.ru',
         'phone': '+996555234567'},
        {'username': 'bakyt_client', 'first_name': 'Бакыт', 'last_name': 'Жумабаев', 'email': 'bakyt@mail.ru',
         'phone': '+996555345678'},
        {'username': 'dinara_client', 'first_name': 'Динара', 'last_name': 'Касымова', 'email': 'dinara@mail.ru',
         'phone': '+996555456789'},
        {'username': 'erkin_client', 'first_name': 'Эркин', 'last_name': 'Мамытов', 'email': 'erkin@mail.ru',
         'phone': '+996555567890'},
        {'username': 'gulnara_client', 'first_name': 'Гульнара', 'last_name': 'Абдиева', 'email': 'gulnara@mail.ru',
         'phone': '+996555678901'},
    ]

    clients = []
    for data in clients_data:
        user = UserProfile.objects.create(
            username=data['username'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            phone_number=data['phone'],
            role='client',
            password=make_password('password123')
        )
        clients.append(user)

    # Owners
    owners_data = [
        {'username': 'askar_owner', 'first_name': 'Аскар', 'last_name': 'Султанов', 'email': 'askar@business.kg',
         'phone': '+996700111222'},
        {'username': 'meerim_owner', 'first_name': 'Мээрим', 'last_name': 'Асанова', 'email': 'meerim@business.kg',
         'phone': '+996700222333'},
        {'username': 'talgat_owner', 'first_name': 'Талгат', 'last_name': 'Исаков', 'email': 'talgat@business.kg',
         'phone': '+996700333444'},
        {'username': 'nazira_owner', 'first_name': 'Назира', 'last_name': 'Бекова', 'email': 'nazira@business.kg',
         'phone': '+996700444555'},
        {'username': 'ulan_owner', 'first_name': 'Улан', 'last_name': 'Кадыров', 'email': 'ulan@business.kg',
         'phone': '+996700555666'},
    ]

    owners = []
    for data in owners_data:
        user = UserProfile.objects.create(
            username=data['username'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            phone_number=data['phone'],
            role='owner',
            password=make_password('password123')
        )
        owners.append(user)

    # Couriers
    couriers_data = [
        {'username': 'kanat_courier', 'first_name': 'Канат', 'last_name': 'Алиев', 'email': 'kanat@courier.kg',
         'phone': '+996770111222'},
        {'username': 'azamat_courier', 'first_name': 'Азамат', 'last_name': 'Осмонов', 'email': 'azamat@courier.kg',
         'phone': '+996770222333'},
        {'username': 'ruslan_courier', 'first_name': 'Руслан', 'last_name': 'Турдубеков', 'email': 'ruslan@courier.kg',
         'phone': '+996770333444'},
        {'username': 'murat_courier', 'first_name': 'Мурат', 'last_name': 'Жолдошев', 'email': 'murat@courier.kg',
         'phone': '+996770444555'},
        {'username': 'adil_courier', 'first_name': 'Адиль', 'last_name': 'Сыдыков', 'email': 'adil@courier.kg',
         'phone': '+996770555666'},
    ]

    couriers = []
    for data in couriers_data:
        user = UserProfile.objects.create(
            username=data['username'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            phone_number=data['phone'],
            role='courier',
            password=make_password('password123')
        )
        couriers.append(user)

    print(f'✓ Создано {len(clients)} клиентов, {len(owners)} владельцев, {len(couriers)} курьеров')
    return {'clients': clients, 'owners': owners, 'couriers': couriers}


def create_categories():
    """Create store categories"""
    print('Создание категорий...')

    categories_data = [
        {'ru': 'Рестораны', 'en': 'Restaurants', 'ky': 'Ресторандар'},
        {'ru': 'Фастфуд', 'en': 'Fast Food', 'ky': 'Тез тамак'},
        {'ru': 'Кофейни', 'en': 'Coffee Shops', 'ky': 'Кофе дүкөндөрү'},
        {'ru': 'Продуктовые магазины', 'en': 'Grocery Stores', 'ky': 'Азык-түлүк дүкөндөрү'},
        {'ru': 'Аптеки', 'en': 'Pharmacies', 'ky': 'Дарыканалар'},
        {'ru': 'Супермаркеты', 'en': 'Supermarkets', 'ky': 'Супермаркеттер'},
    ]

    categories = []
    for data in categories_data:
        category = Category.objects.create(
            category_name=data['ru'],
            category_name_ru=data['ru'],
            category_name_en=data['en'],
            category_name_ky=data['ky']
        )
        categories.append(category)

    print(f'✓ Создано {len(categories)} категорий')
    return categories


def create_stores(categories, owners):
    """Create stores"""
    print('Создание магазинов...')

    stores_data = [
        {
            'name_ru': 'Фараон',
            'name_en': 'Faraon',
            'name_ky': 'Фараон',
            'category': 0,
            'desc_ru': 'Сеть ресторанов восточной кухни. Шашлык, плов, лагман.',
            'desc_en': 'Oriental cuisine restaurant chain. Shashlik, plov, lagman.',
            'desc_ky': 'Чыгыш тамактарынын ресторандар тармагы. Шашлык, палоо, лагман.',
            'owner': 0
        },
        {
            'name_ru': 'KFC Бишкек',
            'name_en': 'KFC Bishkek',
            'name_ky': 'KFC Бишкек',
            'category': 1,
            'desc_ru': 'Любимый фастфуд! Баскеты, бургеры, твистеры. Доставка 30-40 мин.',
            'desc_en': 'Favorite fast food! Baskets, burgers, twisters. Delivery 30-40 min.',
            'desc_ky': 'Сүйүктүү тез тамак! Баскеттер, бургерлер, твистерлер. Жеткирүү 30-40 мүн.',
            'owner': 1
        },
        {
            'name_ru': 'Sierra Coffee',
            'name_en': 'Sierra Coffee',
            'name_ky': 'Сиерра Кофе',
            'category': 2,
            'desc_ru': 'Популярная кофейня в Бишкеке. Авторский кофе, завтраки, десерты.',
            'desc_en': 'Popular coffee shop in Bishkek. Specialty coffee, breakfasts, desserts.',
            'desc_ky': 'Бишкектеги популярдуу кофе дүкөнү. Авторлук кофе, эртең мененки тамак, десерттер.',
            'owner': 2
        },
        {
            'name_ru': 'Глобус',
            'name_en': 'Globus',
            'name_ky': 'Глобус',
            'category': 3,
            'desc_ru': 'Продуктовый супермаркет. Свежие продукты, выпечка, готовая еда.',
            'desc_en': 'Grocery supermarket. Fresh products, bakery, ready meals.',
            'desc_ky': 'Азык-түлүк супермаркети. Жаңы азыктар, печенелер, даяр тамактар.',
            'owner': 3
        },
        {
            'name_ru': 'Планета здоровья',
            'name_en': 'Planet Zdorovya',
            'name_ky': 'Ден соолук планетасы',
            'category': 4,
            'desc_ru': 'Сеть аптек. Лекарства, витамины, косметика, медтехника.',
            'desc_en': 'Pharmacy chain. Medicines, vitamins, cosmetics, medical equipment.',
            'desc_ky': 'Дарыканалар тармагы. Дарылар, витаминдер, косметика, медтехника.',
            'owner': 4
        },
        {
            'name_ru': 'Народный',
            'name_en': 'Narodny',
            'name_ky': 'Элдик',
            'category': 5,
            'desc_ru': 'Крупнейшая сеть супермаркетов. Продукты, бытовая химия, товары для дома.',
            'desc_en': 'Largest supermarket chain. Groceries, household chemicals, home goods.',
            'desc_ky': 'Эң чоң супермаркеттер тармагы. Азыктар, турмуш химиясы, үй буюмдары.',
            'owner': 0
        },
        {
            'name_ru': 'Usta Pizza',
            'name_en': 'Usta Pizza',
            'name_ky': 'Уста Пицца',
            'category': 1,
            'desc_ru': 'Пиццерия №1 в Бишкеке. Большие пиццы, роллы, пасты.',
            'desc_en': 'Pizza place #1 in Bishkek. Large pizzas, rolls, pastas.',
            'desc_ky': 'Бишкектеги №1 пиццерия. Чоң пиццалар, роллдор, пасталар.',
            'owner': 1
        },
        {
            'name_ru': 'Doner House',
            'name_en': 'Doner House',
            'name_ky': 'Донер Хаус',
            'category': 1,
            'desc_ru': 'Вкуснейшие донеры и шаурма в городе! Быстрая доставка.',
            'desc_en': 'Tastiest doners and shawarma in town! Fast delivery.',
            'desc_ky': 'Шаардагы эң даамдуу донерлер жана шаурма! Тез жеткирүү.',
            'owner': 2
        },
        {
            'name_ru': 'Navigator',
            'name_en': 'Navigator',
            'name_ky': 'Навигатор',
            'category': 5,
            'desc_ru': 'Современный супермаркет. Широкий ассортимент продуктов по хорошим ценам.',
            'desc_en': 'Modern supermarket. Wide range of products at good prices.',
            'desc_ky': 'Заманбап супермаркет. Жакшы баада азыктардын кең тандоосу.',
            'owner': 3
        },
        {
            'name_ru': 'Coffee Relax',
            'name_en': 'Coffee Relax',
            'name_ky': 'Кофе Релакс',
            'category': 2,
            'desc_ru': 'Уютная кофейня. Кофе, чай, свежая выпечка, бизнес-ланчи.',
            'desc_en': 'Cozy coffee shop. Coffee, tea, fresh pastries, business lunches.',
            'desc_ky': 'Ыңгайлуу кофе дүкөнү. Кофе, чай, жаңы печенелер, бизнес-түшкү тамак.',
            'owner': 4
        },
    ]

    stores = []
    for idx, data in enumerate(stores_data):
        store = Store.objects.create(
            category=categories[data['category']],
            store_name=data['name_ru'],
            store_name_ru=data['name_ru'],
            store_name_en=data['name_en'],
            store_name_ky=data['name_ky'],
            description=data['desc_ru'],
            description_ru=data['desc_ru'],
            description_en=data['desc_en'],
            description_ky=data['desc_ky'],
            owner=owners[data['owner']],
            store_image=f'store_photos/store_{idx + 1}.jpg'
        )
        stores.append(store)

    print(f'✓ Создано {len(stores)} магазинов')
    return stores


def create_contacts(stores):
    """Create contacts for stores"""
    print('Создание контактов...')

    contacts_data = [
        ['+996312900900', '+996555900900'],  # Фараон
        ['+996312500500', '+996700500500'],  # KFC
        ['+996312456789', '+996555456789'],  # Sierra Coffee
        ['+996312321321', '+996700321321'],  # Глобус
        ['+996312654654', '+996555654654'],  # Планета здоровья
        ['+996312987987', '+996700987987'],  # Народный
        ['+996312777888', '+996555777888'],  # Usta Pizza
        ['+996312999000', '+996700999000'],  # Doner House
        ['+996312111222', '+996555111222'],  # Navigator
        ['+996312333444', '+996700333444'],  # Coffee Relax
    ]

    total = 0
    for idx, store in enumerate(stores):
        for phone_idx, phone in enumerate(contacts_data[idx]):
            Contact.objects.create(
                store=store,
                contact_name=f'Контакт {phone_idx + 1}',
                contact_name_ru=f'Контакт {phone_idx + 1}',
                contact_name_en=f'Contact {phone_idx + 1}',
                contact_name_ky=f'Байланыш {phone_idx + 1}',
                contact_number=phone
            )
            total += 1

    print(f'✓ Создано {total} контактов')


def create_addresses(stores):
    """Create addresses for stores"""
    print('Создание адресов...')

    addresses_data = [
        ['ул. Исанова 87', 'ул. Боконбаева 155', 'проспект Чуй 165'],  # Фараон
        ['ТРЦ Вефа, проспект Чуй 219', 'ул. Киевская 112', 'Ош базар'],  # KFC
        ['ул. Токтогула 101', 'ул. Абдрахманова 176', 'микрорайон Асанбай'],  # Sierra
        ['ул. Фрунзе 547', 'микрорайон Джал 23', 'проспект Манаса 40'],  # Глобус
        ['ул. Московская 172', 'ул. Юнусалиева 123', 'ул. Ахунбаева 119'],  # Планета
        ['проспект Манаса 40', 'ул. Ибраимова 67', 'ул. Гоголя 89'],  # Народный
        ['ул. Абдрахманова 200', 'микрорайон Восток-5', 'ул. Киевская 77'],  # Usta Pizza
        ['ул. Чуй 255', 'микрорайон Джал', 'Ош базар'],  # Doner House
        ['ул. Токтогула 256', 'проспект Жибек Жолу 34', 'микрорайон Арча-Бешик'],  # Navigator
        ['ул. Боконбаева 12', 'проспект Манаса 15', 'ул. Исанова 23'],  # Coffee Relax
    ]

    total = 0
    for idx, store in enumerate(stores):
        for address in addresses_data[idx]:
            Address.objects.create(
                store=store,
                address_name=address,
                address_name_ru=address,
                address_name_en=address,
                address_name_ky=address
            )
            total += 1

    print(f'✓ Создано {total} адресов')


def create_menus(stores):
    """Create menus for stores"""
    print('Создание меню...')

    menus_data = [
        ['Шашлык', 'Плов и горячее', 'Салаты'],  # Фараон
        ['Баскеты', 'Бургеры', 'Закуски'],  # KFC
        ['Кофе', 'Завтраки', 'Десерты'],  # Sierra Coffee
        ['Молочные продукты', 'Хлеб и выпечка', 'Фрукты и овощи'],  # Глобус
        ['Лекарства', 'Витамины', 'Косметика'],  # Планета здоровья
        ['Бакалея', 'Мясо и рыба', 'Бытовая химия'],  # Народный
        ['Пицца', 'Роллы', 'Паста'],  # Usta Pizza
        ['Донеры', 'Шаурма', 'Напитки'],  # Doner House
        ['Продукты', 'Готовая еда', 'Напитки'],  # Navigator
        ['Кофе и чай', 'Выпечка', 'Ланчи'],  # Coffee Relax
    ]

    all_menus = []
    for idx, store in enumerate(stores):
        for menu_name in menus_data[idx]:
            menu = StoreMenu.objects.create(
                store=store,
                menu_name=f'{store.store_name} - {menu_name}',
                menu_name_ru=f'{store.store_name} - {menu_name}',
                menu_name_en=f'{store.store_name} - {menu_name}',
                menu_name_ky=f'{store.store_name} - {menu_name}'
            )
            all_menus.append(menu)

    print(f'✓ Создано {len(all_menus)} меню')
    return all_menus


def create_products(menus):
    """Create products"""
    print('Создание товаров...')

    products_by_menu = [
        # Фараон - Шашлык
        [
            ('Шашлык из баранины', 'Lamb Shashlik', 'Козу шашлык', 'Сочный шашлык из отборной баранины (6 шт)',
             'Juicy shashlik from selected lamb (6 pcs)', 'Тандалган козу этинен ширелүү шашлык (6 даана)', 420),
            ('Шашлык из курицы', 'Chicken Shashlik', 'Тоок шашлык', 'Нежный куриный шашлык (6 шт)',
             'Tender chicken shashlik (6 pcs)', 'Жумшак тоок шашлык (6 даана)', 280),
            ('Шашлык микс', 'Mixed Shashlik', 'Аралаш шашлык', 'Ассорти из баранины и курицы (8 шт)',
             'Assortment of lamb and chicken (8 pcs)', 'Козу жана тоок эттеринин ассортименти (8 даана)', 380),
            ('Люля-кебаб', 'Lula Kebab', 'Люля-кебаб', 'Рубленый шашлык из баранины (4 шт)',
             'Minced lamb kebab (4 pcs)', 'Майдаланган козу шашлыгы (4 даана)', 320),
        ],
        # Фараон - Плов и горячее
        [
            ('Плов классический 500г', 'Classic Plov 500g', 'Классикалык палоо 500г', 'Узбекский плов с бараниной',
             'Uzbek plov with lamb', 'Өзбек палоосу козу эти менен', 350),
            ('Лагман 450г', 'Lagman 450g', 'Лагман 450г', 'Уйгурская лапша с мясом', 'Uyghur noodles with meat',
             'Уйгур кеспеси эт менен', 320),
            ('Шурпа 500мл', 'Shorpo 500ml', 'Шорпо 500мл', 'Густой мясной суп', 'Thick meat soup', 'Калың эт шорпосу',
             250),
        ],
        # Фараон - Салаты
        [
            ('Ачик-чучук', 'Achik-chuchuk', 'Ачык-чучук', 'Томаты, лук, зелень', 'Tomatoes, onion, greens',
             'Помидор, пияз, жашылча', 150),
            ('Салат Цезарь', 'Caesar Salad', 'Цезарь салаты', 'С курицей и соусом', 'With chicken and sauce',
             'Тоок жана соус менен', 280),
        ],
        # KFC - Баскеты
        [
            ('Баскет 5 кусочков', 'Basket 5 pieces', 'Баскет 5 бөлүк', 'Острые крылышки 5 шт', 'Spicy wings 5 pcs',
             'Ачуу канаттар 5 даана', 390),
            ('Баскет 10 кусочков', 'Basket 10 pieces', 'Баскет 10 бөлүк', 'Острые крылышки 10 шт', 'Spicy wings 10 pcs',
             'Ачуу канаттар 10 даана', 650),
            ('Стрипсы 5 шт', 'Strips 5 pcs', 'Стрипс 5 даана', 'Куриные стрипсы', 'Chicken strips', 'Тоок стрипстери',
             320),
        ],
        # KFC - Бургеры
        [
            ('Твистер', 'Twister', 'Твистер', 'Лаваш с курицей', 'Wrap with chicken', 'Тоок менен лаваш', 280),
            ('Чикен Бургер', 'Chicken Burger', 'Чикен Бургер', 'Бургер с хрустящей курицей',
             'Burger with crispy chicken', 'Шыргылдаган тоок бургери', 290),
            ('Boxmaster', 'Boxmaster', 'Boxmaster', 'Большой бургер с курицей', 'Large chicken burger',
             'Чоң тоок бургери', 380),
        ],
        # KFC - Закуски
        [
            ('Картофель фри', 'French Fries', 'Картошка фри', 'Порция картофеля фри', 'Portion of french fries',
             'Картошка фри порциясы', 120),
            ('Картофель по-деревенски', 'Country Fries', 'Айылдык картошка', 'Картофель дольками', 'Potato wedges',
             'Бөлүктөрдөгү картошка', 150),
            ('Кола 0.5л', 'Cola 0.5L', 'Кола 0.5л', 'Coca-Cola', 'Coca-Cola', 'Кока-Кола', 90),
        ],
        # Sierra Coffee - Кофе
        [
            ('Капучино', 'Cappuccino', 'Капучино', 'Двойной эспрессо с молоком', 'Double espresso with milk',
             'Кош эспрессо сүт менен', 200),
            ('Латте', 'Latte', 'Латте', 'Эспрессо с большим количеством молока', 'Espresso with lots of milk',
             'Көп сүт менен эспрессо', 220),
            ('Флэт Уайт', 'Flat White', 'Флэт Уайт', 'Двойной эспрессо с бархатной пенкой',
             'Double espresso with velvety foam', 'Кош эспрессо баркыт көбүк менен', 240),
            ('Американо', 'Americano', 'Американо', 'Классический черный кофе', 'Classic black coffee',
             'Классикалык кара кофе', 150),
        ],
        # Sierra Coffee - Завтраки
        [
            ('Круассан с ветчиной', 'Ham Croissant', 'Ветчина круассаны', 'Свежий круассан с ветчиной и сыром',
             'Fresh croissant with ham and cheese', 'Жаңы круассан ветчина жана сыр менен', 250),
            ('Омлет', 'Omelet', 'Омлет', 'Классический омлет с овощами', 'Classic omelet with vegetables',
             'Классикалык омлет жашылча менен', 280),
            ('Панкейки', 'Pancakes', 'Панкейктер', 'Американские панкейки с сиропом (3 шт)',
             'American pancakes with syrup (3 pcs)', 'Америкалык панкейктер сироп менен (3 даана)', 320),
        ],
        # Sierra Coffee - Десерты
        [
            ('Чизкейк Нью-Йорк', 'New York Cheesecake', 'Нью-Йорк чизкейк', 'Классический американский чизкейк',
             'Classic American cheesecake', 'Классикалык америкалык чизкейк', 280),
            ('Тирамису', 'Tiramisu', 'Тирамису', 'Итальянский десерт с маскарпоне', 'Italian dessert with mascarpone',
             'Маскарпоне менен италиялык десерт', 300),
            ('Эклер', 'Eclair', 'Эклер', 'Французское пирожное', 'French pastry', 'Француз печенеси', 180),
        ],
        # Глобус - Молочные продукты
        [
            ('Молоко "Ак-Суу" 1л', 'Ak-Suu Milk 1L', 'Ак-Суу сүтү 1л', 'Свежее пастеризованное молоко',
             'Fresh pasteurized milk', 'Жаңы пастеризацияланган сүт', 85),
            ('Кефир 900г', 'Kefir 900g', 'Кефир 900г', 'Натуральный кефир', 'Natural kefir', 'Табигый кефир', 95),
            ('Сметана 20% 300г', 'Sour Cream 20% 300g', 'Каймак 20% 300г', 'Густая сметана', 'Thick sour cream',
             'Калың каймак', 120),
            ('Творог 5% 400г', 'Cottage Cheese 5% 400g', 'Быштак 5% 400г', 'Домашний творог', 'Homemade cottage cheese',
             'Үй быштагы', 180),
        ],
        # Глобус - Хлеб и выпечка
        [
            ('Лепешка тандырная', 'Tandoor Flatbread', 'Тандыр нан', 'Свежая тандырная лепешка',
             'Fresh tandoor flatbread', 'Жаңы тандыр нан', 35),
            ('Хлеб "Дарман"', 'Darman Bread', 'Дарман нан', 'Нарезной белый хлеб', 'Sliced white bread',
             'Кесилген ак нан', 45),
            ('Самса с мясом', 'Meat Samsa', 'Эт самса', 'Горячая самса', 'Hot samsa', 'Ысык самса', 60),
        ],
        # Глобус - Фрукты и овощи
        [
            ('Яблоки 1кг', 'Apples 1kg', 'Алма 1кг', 'Местные яблоки', 'Local apples', 'Жергиликтүү алмалар', 150),
            ('Бананы 1кг', 'Bananas 1kg', 'Банан 1кг', 'Свежие бананы', 'Fresh bananas', 'Жаңы банандар', 180),
            ('Помидоры 1кг', 'Tomatoes 1kg', 'Помидор 1кг', 'Местные помидоры', 'Local tomatoes',
             'Жергиликтүү помидорлор', 130),
        ],
        # Планета здоровья - Лекарства
        [
            ('Цитрамон 20 таб', 'Citramon 20 tabs', 'Цитрамон 20 таб', 'От головной боли', 'For headache',
             'Баш оорууга каршы', 95),
            ('Нурофен 200мг', 'Nurofen 200mg', 'Нурофен 200мг', 'Жаропонижающее', 'Antipyretic', 'Ысыкты түшүргүч',
             280),
            ('Амоксиклав', 'Amoxiclav', 'Амоксиклав', 'Антибиотик широкого спектра', 'Broad-spectrum antibiotic',
             'Кеңири спектрдүү антибиотик', 420),
        ],
        # Планета здоровья - Витамины
        [
            ('Витамин С 1000мг', 'Vitamin C 1000mg', 'Витамин С 1000мг', 'Аскорбиновая кислота', 'Ascorbic acid',
             'Аскорбин кислотасы', 180),
            ('Мультивитамины Компливит', 'Complivit Multivitamins', 'Компливит мультивитаминдер',
             'Комплекс витаминов и минералов', 'Complex of vitamins and minerals',
             'Витаминдер жана минералдар комплекси', 350),
            ('Омега-3', 'Omega-3', 'Омега-3', 'Рыбий жир в капсулах', 'Fish oil in capsules',
             'Капсулалардагы балык майы', 450),
        ],
        # Планета здоровья - Косметика
        [
            ('Nivea крем для рук', 'Nivea Hand Cream', 'Nivea кол кремі', 'Увлажняющий крем 100мл',
             'Moisturizing cream 100ml', 'Нымдуу крем 100мл', 280),
            ('Пантенол спрей', 'Panthenol Spray', 'Пантенол спрей', 'От ожогов и ран', 'For burns and wounds',
             'Күйүктөр жана жаракаттар үчүн', 320),
        ],
        # Народный - Бакалея
        [
            ('Рис "Лазат" 1кг', 'Lazat Rice 1kg', 'Лазат күрүчү 1кг', 'Узбекский рис девзира', 'Uzbek devzira rice',
             'Өзбек девзира күрүчү', 180),
            ('Гречка 1кг', 'Buckwheat 1kg', 'Караган 1кг', 'Алтайская гречка', 'Altai buckwheat', 'Алтай карагаты',
             140),
            ('Мука высший сорт 2кг', 'Flour Premium 2kg', 'Жогорку сорттогу ун 2кг', 'Пшеничная мука', 'Wheat flour',
             'Буудай уну', 180),
            ('Масло подсолнечное "Солнце" 1л', 'Sunflower Oil 1L', 'Күнбагыш майы 1л', 'Рафинированное масло',
             'Refined oil', 'Тазаланган май', 195),
        ],
        # Народный - Мясо и рыба
        [
            ('Курица охлажденная 1кг', 'Chilled Chicken 1kg', 'Муздатылган тоок 1кг', 'Свежая курица', 'Fresh chicken',
             'Жаңы тоок', 320),
            ('Говядина мраморная 1кг', 'Marbled Beef 1kg', 'Мраморлуу уй эти 1кг', 'Премиум говядина', 'Premium beef',
             'Премиум уй эти', 850),
            ('Фарш говяжий 500г', 'Ground Beef 500g', 'Майдаланган уй эти 500г', 'Свежий фарш', 'Fresh ground meat',
             'Жаңы майдаланган эт', 380),
        ],
        # Народный - Бытовая химия
        [
            ('Fairy 500мл', 'Fairy 500ml', 'Fairy 500мл', 'Средство для мытья посуды', 'Dishwashing liquid',
             'Идиш жуугуч суюктук', 220),
            ('Tide порошок 3кг', 'Tide Powder 3kg', 'Tide порошогу 3кг', 'Стиральный порошок', 'Laundry detergent',
             'Кир жуугуч порошок', 580),
            ('Domestos 1л', 'Domestos 1L', 'Domestos 1л', 'Чистящее средство', 'Cleaning agent', 'Тазалоочу каражат',
             340),
        ],
        # Usta Pizza - Пицца
        [
            ('Пицца Маргарита 30см', 'Pizza Margherita 30cm', 'Маргарита пицца 30см', 'Томаты, моцарелла, базилик',
             'Tomatoes, mozzarella, basil', 'Помидор, моцарелла, райхан', 450),
            ('Пицца Пепперони 30см', 'Pizza Pepperoni 30cm', 'Пепперони пицца 30см', 'Острая салями, сыр',
             'Spicy salami, cheese', 'Ачуу салями, сыр', 520),
            ('Пицца 4 сыра 30см', 'Pizza 4 Cheeses 30cm', '4 сыр пицца 30см', 'Ассорти из 4 видов сыра',
             '4 types of cheese', '4 түрдүү сыр', 580),
            ('Пицца Мясная 35см', 'Meat Pizza 35cm', 'Эттүү пицца 35см', 'Говядина, курица, бекон',
             'Beef, chicken, bacon', 'Уй эти, тоок, бекон', 650),
        ],
        # Usta Pizza - Роллы
        [
            ('Ролл Калифорния', 'California Roll', 'Калифорния ролл', 'Краб, авокадо, огурец (8 шт)',
             'Crab, avocado, cucumber (8 pcs)', 'Краб, авокадо, баклажан (8 даана)', 380),
            ('Ролл Филадельфия', 'Philadelphia Roll', 'Филадельфия ролл', 'Лосось, сливочный сыр (8 шт)',
             'Salmon, cream cheese (8 pcs)', 'Лосось, каймактуу сыр (8 даана)', 480),
            ('Ролл Острый', 'Spicy Roll', 'Ачуу ролл', 'Курица, острый соус (8 шт)', 'Chicken, spicy sauce (8 pcs)',
             'Тоок, ачуу соус (8 даана)', 320),
        ],
        # Usta Pizza - Паста
        [
            ('Паста Карбонара', 'Pasta Carbonara', 'Карбонара паста', 'Бекон, сливки, сыр', 'Bacon, cream, cheese',
             'Бекон, каймак, сыр', 380),
            ('Паста Болоньезе', 'Pasta Bolognese', 'Болоньезе паста', 'Говяжий фарш, томатный соус',
             'Ground beef, tomato sauce', 'Майдаланган эт, помидор соусу', 420),
        ],
        # Doner House - Донеры
        [
            ('Донер классический', 'Classic Doner', 'Классикалык донер', 'Курица, овощи, соус в лаваше',
             'Chicken, vegetables, sauce in lavash', 'Тоок, жашылчалар, соус лавашта', 280),
            ('Донер острый', 'Spicy Doner', 'Ачуу донер', 'С острым соусом и халапеньо',
             'With spicy sauce and jalapeno', 'Ачуу соус жана халапеньо менен', 300),
            ('Донер XXL', 'Doner XXL', 'Донер XXL', 'Двойная порция мяса и овощей',
             'Double portion of meat and vegetables', 'Эт жана жашылчанын кош порциясы', 420),
        ],
        # Doner House - Шаурма
        [
            ('Шаурма в лаваше', 'Shawarma in Lavash', 'Лаваштагы шаурма', 'Классическая шаурма с курицей',
             'Classic chicken shawarma', 'Тоок менен классикалык шаурма', 250),
            ('Шаурма в пите', 'Shawarma in Pita', 'Питадагы шаурма', 'Шаурма в пите с говядиной',
             'Shawarma in pita with beef', 'Уй эти менен питадагы шаурма', 320),
            ('Фалафель', 'Falafel', 'Фалафель', 'Вегетарианская шаурма', 'Vegetarian shawarma', 'Вегетариандык шаурма',
             220),
        ],
        # Doner House - Напитки
        [
            ('Айран 500мл', 'Ayran 500ml', 'Айран 500мл', 'Освежающий айран', 'Refreshing ayran', 'Сергитүүчү айран',
             80),
            ('Кола 0.5л', 'Cola 0.5L', 'Кола 0.5л', 'Coca-Cola', 'Coca-Cola', 'Кока-Кола', 90),
            ('Сок 1л', 'Juice 1L', 'Сок 1л', 'Натуральный сок', 'Natural juice', 'Табигый ширесинин', 150),
        ],
        # Navigator - Продукты
        [
            ('Яйца 10 шт', 'Eggs 10 pcs', 'Жумуртка 10 даана', 'Свежие куриные яйца', 'Fresh chicken eggs',
             'Жаңы тоок жумурткалары', 120),
            ('Сахар 1кг', 'Sugar 1kg', 'Кант 1кг', 'Белый сахар-песок', 'White granulated sugar', 'Ак кумдак кант', 95),
            ('Соль 1кг', 'Salt 1kg', 'Туз 1кг', 'Поваренная соль', 'Table salt', 'Тамак тузу', 45),
        ],
        # Navigator - Готовая еда
        [
            ('Салат Оливье 200г', 'Olivier Salad 200g', 'Оливье салаты 200г', 'Готовый салат', 'Ready-made salad',
             'Даяр салат', 180),
            ('Голубцы 300г', 'Cabbage Rolls 300g', 'Голубцы 300г', 'Голубцы с мясом (3 шт)',
             'Cabbage rolls with meat (3 pcs)', 'Эт менен голубцы (3 даана)', 220),
        ],
        # Navigator - Напитки
        [
            ('Вода "Ак-Суу" 5л', 'Ak-Suu Water 5L', 'Ак-Суу суу 5л', 'Питьевая вода', 'Drinking water', 'Ичүүчү суу',
             95),
            ('Спрайт 1л', 'Sprite 1L', 'Спрайт 1л', 'Газированный напиток', 'Carbonated drink', 'Газдалган суусундук',
             120),
        ],
        # Coffee Relax - Кофе и чай
        [
            ('Эспрессо', 'Espresso', 'Эспрессо', 'Двойной эспрессо', 'Double espresso', 'Кош эспрессо', 140),
            ('Раф кофе', 'Raf Coffee', 'Раф кофе', 'Кофе со сливками и ванилью', 'Coffee with cream and vanilla',
             'Каймак жана ваниль менен кофе', 260),
            ('Зеленый чай', 'Green Tea', 'Жашыл чай', 'Китайский зеленый чай', 'Chinese green tea', 'Кытай жашыл чайы',
             120),
        ],
        # Coffee Relax - Выпечка
        [
            ('Круассан классический', 'Classic Croissant', 'Классикалык круассан', 'Французский круассан',
             'French croissant', 'Француз круассаны', 150),
            ('Маффин шоколадный', 'Chocolate Muffin', 'Шоколад маффин', 'С шоколадной крошкой', 'With chocolate chips',
             'Шоколад чабалары менен', 180),
            ('Пончик', 'Donut', 'Пончик', 'Классический пончик с глазурью', 'Classic glazed donut',
             'Классикалык глазурь пончик', 120),
        ],
        # Coffee Relax - Ланчи
        [
            ('Бизнес-ланч', 'Business Lunch', 'Бизнес-түшкү тамак', 'Суп, второе, напиток', 'Soup, main course, drink',
             'Шорпо, экинчи тамак, ичимдик', 350),
            ('Сэндвич клаб', 'Club Sandwich', 'Клаб сэндвич', 'Курица, бекон, овощи', 'Chicken, bacon, vegetables',
             'Тоок, бекон, жашылчалар', 320),
        ],
    ]

    all_products = []
    for menu_idx, menu in enumerate(menus):
        if menu_idx < len(products_by_menu):
            for product_data in products_by_menu[menu_idx]:
                product = Product.objects.create(
                    store=menu,
                    product_name=product_data[0],
                    product_name_ru=product_data[0],
                    product_name_en=product_data[1],
                    product_name_ky=product_data[2],
                    product_description=product_data[3],
                    product_description_ru=product_data[3],
                    product_description_en=product_data[4],
                    product_description_ky=product_data[5],
                    price=product_data[6],
                    quantity=random.randint(1, 100),
                    product_image=f'product_photos/product_{menu_idx}_{product_data[0][:10]}.jpg'
                )
                all_products.append(product)

    print(f'✓ Создано {len(all_products)} товаров')
    return all_products
    """Create products"""
    print('Создание товаров...')

    products_by_menu = [
        # Нават - Плов и вторые
        [
            ('Плов классический', 'Plov Classic', 'Классикалык палоо', 'Традиционный узбекский плов с бараниной',
             'Traditional Uzbek plov with lamb', 'Салттуу өзбек палоосу козу этинен', 350),
            ('Лагман', 'Lagman', 'Лагман', 'Домашняя лапша с мясом и овощами',
             'Homemade noodles with meat and vegetables', 'Үй жасалган кеспе эт жана жашылчалар менен', 280),
            ('Манты', 'Manti', 'Манты', 'Паровые манты с мясом (4 шт)', 'Steamed dumplings with meat (4 pcs)',
             'Буу манты эт менен (4 даана)', 200),
            ('Шурпа', 'Shorpo', 'Шорпо', 'Наваристый мясной суп', 'Rich meat soup', 'Майлуу эт шорпосу', 220),
            ('Самса с мясом', 'Samsa with meat', 'Эт самса', 'Хрустящая выпечка с бараниной', 'Crispy pastry with lamb',
             'Шыргылдаган козу эти менен', 80),
        ],
        # Нават - Салаты
        [
            ('Ачичук', 'Achichuk', 'Ачычык', 'Томаты с луком и зеленью', 'Tomatoes with onion and herbs',
             'Помидор пияз жана жашылча менен', 120),
            ('Салат Нават', 'Navat Salad', 'Наават салаты', 'Фирменный салат с мясом', 'Signature salad with meat',
             'Фирмалык эт салат', 180),
            ('Овощной салат', 'Vegetable Salad', 'Жашылча салаты', 'Свежие сезонные овощи', 'Fresh seasonal vegetables',
             'Жаңы сезондук жашылчалар', 150),
        ],
        # Нават - Десерты
        [
            ('Чак-чак', 'Chak-chak', 'Чак-чак', 'Восточная сладость с медом', 'Eastern sweet with honey',
             'Чыгыш таттуусу бал менен', 130),
            ('Халва', 'Halva', 'Алуа', 'Традиционная халва', 'Traditional halva', 'Салттуу алуа', 100),
        ],
        # Burger King - Бургеры
        [
            ('Воппер', 'Whopper', 'Воппер', 'Классический бургер с говядиной', 'Classic burger with beef',
             'Классикалык уй эти бургери', 320),
            ('Чикен Роял', 'Chicken Royal', 'Чикен Роял', 'Бургер с куриной котлетой', 'Burger with chicken patty',
             'Тоок котлети менен бургер', 290),
            ('Двойной Чизбургер', 'Double Cheeseburger', 'Кош Чизбургер', 'Двойная котлета с сыром',
             'Double patty with cheese', 'Кош котлет сыр менен', 280),
            ('Воппер Джуниор', 'Whopper Junior', 'Воппер Джуниор', 'Уменьшенная версия Воппера',
             'Smaller version of Whopper', 'Воппердин кичирээк версиясы', 200),
        ],
        # Burger King - Картофель
        [
            ('Картофель фри большой', 'French Fries Large', 'Чоң фри картошка', 'Хрустящий картофель', 'Crispy fries',
             'Шыргылдаган картошка', 150),
            ('Луковые кольца', 'Onion Rings', 'Пияз шакектери', 'Жареный лук в панировке', 'Fried onion rings',
             'Куурулган пияз шакектери', 120),
            ('Наггетсы 6 шт', 'Nuggets 6 pcs', 'Наггетс 6 даана', 'Куриные наггетсы', 'Chicken nuggets',
             'Тоок наггетстери', 180),
        ],
        # Burger King - Напитки
        [
            ('Кока-Кола 0.5л', 'Coca-Cola 0.5L', 'Кока-Кола 0.5л', 'Газированный напиток', 'Carbonated drink',
             'Газдалган суусундук', 80),
            ('Фанта 0.5л', 'Fanta 0.5L', 'Фанта 0.5л', 'Апельсиновый напиток', 'Orange drink', 'Апельсин суусундугу',
             80),
            ('Милкшейк ванильный', 'Vanilla Milkshake', 'Ванилдүү милкшейк', 'Молочный коктейль', 'Milk shake',
             'Сүт коктейли', 150),
        ],
        # Coffee Boom - Кофе
        [
            ('Капучино', 'Cappuccino', 'Капучино', 'Эспрессо с молочной пеной', 'Espresso with milk foam',
             'Эспрессо сүт көбүгү менен', 180),
            ('Латте', 'Latte', 'Латте', 'Кофе с молоком', 'Coffee with milk', 'Кофе сүт менен', 190),
            ('Американо', 'Americano', 'Американо', 'Классический черный кофе', 'Classic black coffee',
             'Классикалык кара кофе', 140),
            ('Раф кофе', 'Raf Coffee', 'Раф кофе', 'Кофе со сливками', 'Coffee with cream', 'Кофе каймак менен', 220),
        ],
        # Coffee Boom - Десерты
        [
            ('Чизкейк Нью-Йорк', 'Cheesecake New York', 'Нью-Йорк чизкейк', 'Классический чизкейк',
             'Classic cheesecake', 'Классикалык чизкейк', 250),
            ('Тирамису', 'Tiramisu', 'Тирамису', 'Итальянский десерт', 'Italian dessert', 'Италиялык десерт', 280),
            ('Круассан с шоколадом', 'Chocolate Croissant', 'Шоколад круассан', 'Французская выпечка', 'French pastry',
             'Француз печенеси', 150),
        ],
        # Coffee Boom - Чай
        [
            ('Зеленый чай', 'Green Tea', 'Жашыл чай', 'Китайский зеленый чай', 'Chinese green tea', 'Кытай жашыл чайы',
             120),
            ('Черный чай', 'Black Tea', 'Кара чай', 'Цейлонский чай', 'Ceylon tea', 'Цейлон чайы', 100),
        ],
        # Народный - Молочка
        [
            ('Молоко 1л', 'Milk 1L', 'Сүт 1л', 'Свежее молоко', 'Fresh milk', 'Жаңы сүт', 70),
            ('Сметана 200г', 'Sour Cream 200g', 'Каймак 200г', 'Домашняя сметана', 'Homemade sour cream', 'Үй каймагы',
             90),
            ('Творог 500г', 'Cottage Cheese 500g', 'Быштак 500г', 'Фермерский творог', 'Farm cottage cheese',
             'Фермалык быштак', 180),
            ('Айран 1л', 'Ayran 1L', 'Айран 1л', 'Национальный напиток', 'National drink', 'Улуттук суусундук', 60),
        ],
        # Народный - Хлеб
        [
            ('Лепешка', 'Flatbread', 'Нан', 'Свежая лепешка', 'Fresh flatbread', 'Жаңы нан', 30),
            ('Хлеб белый', 'White Bread', 'Ак нан', 'Нарезной батон', 'Sliced loaf', 'Кесилген нан', 40),
        ],
        # Народный - Овощи
        [
            ('Помидоры 1кг', 'Tomatoes 1kg', 'Помидор 1кг', 'Местные помидоры', 'Local tomatoes',
             'Жергиликтүү помидорлор', 120),
            ('Огурцы 1кг', 'Cucumbers 1kg', 'Баклажан 1кг', 'Свежие огурцы', 'Fresh cucumbers', 'Жаңы баклажандар',
             100),
            ('Картофель 1кг', 'Potatoes 1kg', 'Картошка 1кг', 'Молодой картофель', 'Young potatoes', 'Жаш картошка',
             45),
        ],
        # Фармация - Лекарства
        [
            ('Аспирин 20 таб', 'Aspirin 20 tabs', 'Аспирин 20 таб', 'Жаропонижающее', 'Antipyretic', 'Ысыкты түшүргүч',
             80),
            ('Но-шпа 40 таб', 'No-spa 40 tabs', 'Но-шпа 40 таб', 'Спазмолитик', 'Antispasmodic', 'Спазмолитик', 280),
            ('Амоксициллин', 'Amoxicillin', 'Амоксициллин', 'Антибиотик', 'Antibiotic', 'Антибиотик', 150),
            ('Парацетамол', 'Paracetamol', 'Парацетамол', 'Жаропонижающее', 'Antipyretic', 'Ысыкты түшүргүч', 60),
        ],
        # Фармация - Витамины
        [
            ('Витамин С', 'Vitamin C', 'Витамин С', 'Аскорбиновая кислота', 'Ascorbic acid', 'Аскорбин кислотасы', 120),
            ('Мультивитамины', 'Multivitamins', 'Мультивитаминдер', 'Комплекс витаминов', 'Vitamin complex',
             'Витаминдер комплекси', 350),
        ],
        # Фармация - Медизделия
        [
            ('Бинт стерильный', 'Sterile Bandage', 'Стерилдүү бинт', 'Перевязочный материал', 'Dressing material',
             'Таңуу материалы', 40),
            ('Пластырь', 'Band-aid', 'Пластырь', 'Набор пластырей', 'Band-aid set', 'Пластырь топтому', 80),
        ],
        # Beta - Бакалея
        [
            ('Рис 1кг', 'Rice 1kg', 'Күрүч 1кг', 'Длиннозерный рис', 'Long grain rice', 'Узун дан күрүч', 120),
            ('Гречка 1кг', 'Buckwheat 1kg', 'Караган 1кг', 'Крупа гречневая', 'Buckwheat groats', 'Караган дан', 100),
            ('Макароны 500г', 'Pasta 500g', 'Макарон 500г', 'Итальянские макароны', 'Italian pasta',
             'Италиялык макарон', 90),
            ('Масло подсолнечное 1л', 'Sunflower Oil 1L', 'Күнбагыш майы 1л', 'Рафинированное масло', 'Refined oil',
             'Тазаланган май', 150),
        ],
        # Beta - Мясо
        [
            ('Курица 1кг', 'Chicken 1kg', 'Тоок 1кг', 'Охлажденная курица', 'Chilled chicken', 'Муздатылган тоок', 280),
            ('Говядина 1кг', 'Beef 1kg', 'Уй эти 1кг', 'Мраморная говядина', 'Marbled beef', 'Мраморлуу уй эти', 650),
            ('Фарш говяжий 500г', 'Ground Beef 500g', 'Майдаланган уй эти 500г', 'Свежий фарш', 'Fresh ground meat',
             'Жаңы фарш', 350),
        ],
        # Beta - Бытовая химия
        [
            ('Fairy 500мл', 'Fairy 500ml', 'Fairy 500мл', 'Средство для посуды', 'Dish soap', 'Идиш жуугуч', 180),
            ('Порошок Tide', 'Tide Powder', 'Tide порошогу', 'Стиральный порошок', 'Laundry detergent',
             'Кир жуугуч порошок', 450),
        ],
    ]

    all_products = []
    for menu_idx, menu in enumerate(menus):
        if menu_idx < len(products_by_menu):
            for product_data in products_by_menu[menu_idx]:
                product = Product.objects.create(
                    store=menu,
                    product_name=product_data[0],
                    product_name_ru=product_data[0],
                    product_name_en=product_data[1],
                    product_name_ky=product_data[2],
                    product_description=product_data[3],
                    product_description_ru=product_data[3],
                    product_description_en=product_data[4],
                    product_description_ky=product_data[5],
                    price=product_data[6],
                    quantity=random.randint(1, 100),
                    product_image=f'product_photos/product_{menu_idx}_{product_data[0][:10]}.jpg'
                )
                all_products.append(product)

    print(f'✓ Создано {len(all_products)} товаров')
    return all_products


def create_orders(clients, couriers, products):
    """Create orders"""
    print('Создание заказов...')

    addresses_data = [
        {
            'ru': 'ул. Ахунбаева 119, кв. 45',
            'en': '119 Akhunbaev St, apt. 45',
            'ky': 'Ахунбаев көчөсү 119, 45-батир'
        },
        {
            'ru': 'микрорайон Асанбай, дом 12',
            'en': 'Asanbai microdistrict, building 12',
            'ky': 'Асанбай чакасы, 12-үй'
        },
        {
            'ru': 'ул. Токтогула 256, офис 301',
            'en': '256 Toktogul St, office 301',
            'ky': 'Токтогул көчөсү 256, 301-офис'
        },
        {
            'ru': 'ул. Киевская 77, кв. 89',
            'en': '77 Kievskaya St, apt. 89',
            'ky': 'Киев көчөсү 77, 89-батир'
        },
        {
            'ru': 'проспект Манаса 34, кв. 12',
            'en': '34 Manas Ave, apt. 12',
            'ky': 'Манас проспекти 34, 12-батир'
        },
        {
            'ru': 'ул. Московская 201, подъезд 3',
            'en': '201 Moskovskaya St, entrance 3',
            'ky': 'Москва көчөсү 201, 3-кире бериш'
        },
    ]

    statuses_data = [
        {'ru': 'pending', 'en': 'pending', 'ky': 'күтүүдө'},
        {'ru': 'delivered', 'en': 'delivered', 'ky': 'жеткирилди'},
        {'ru': 'delivered', 'en': 'delivered', 'ky': 'жеткирилди'},
        {'ru': 'pending', 'en': 'pending', 'ky': 'күтүүдө'},
        {'ru': 'canceled', 'en': 'canceled', 'ky': 'жокко чыгарылды'},
        {'ru': 'delivered', 'en': 'delivered', 'ky': 'жеткирилди'},
    ]

    orders = []
    for i in range(6):
        order = Order.objects.create(
            client=clients[i],
            products=random.choice(products),
            status=statuses_data[i]['ru'],
            status_ru=statuses_data[i]['ru'],
            status_en=statuses_data[i]['en'],
            status_ky=statuses_data[i]['ky'],
            delivery_address=addresses_data[i]['ru'],
            delivery_address_ru=addresses_data[i]['ru'],
            delivery_address_en=addresses_data[i]['en'],
            delivery_address_ky=addresses_data[i]['ky'],
            courier=couriers[i % len(couriers)]
        )
        orders.append(order)

    print(f'✓ Создано {len(orders)} заказов')
    return orders


def create_courier_assignments(couriers, orders):
    """Create courier product assignments"""
    print('Создание назначений курьеров...')

    for i in range(5):
        status_ru = 'занят' if orders[i].status == 'pending' else 'свободен'
        status_en = 'busy' if orders[i].status == 'pending' else 'available'
        status_ky = 'бош эмес' if orders[i].status == 'pending' else 'бош'

        CourierProduct.objects.create(
            user=couriers[i],
            current_orders=orders[i],
            courier_status=status_en,
            courier_status_ru=status_ru,
            courier_status_en=status_en,
            courier_status_ky=status_ky
        )

    print('✓ Создано 5 назначений курьеров')


def create_reviews(clients, stores, couriers):
    """Create reviews"""
    print('Создание отзывов...')

    store_reviews = [
        {
            'ru': 'Шашлык просто огонь! Очень сочный и вкусный.',
            'en': 'Shashlik is amazing! Very juicy and tasty.',
            'ky': 'Шашлык абдан сонун! Ширелүү жана даамдуу.',
            'rating': 5
        },
        {
            'ru': 'KFC как всегда на высоте. Доставили горячим за 30 минут.',
            'en': 'KFC as always great. Delivered hot in 30 minutes.',
            'ky': 'KFC адаттагыдай эле мыкты. 30 мүнөттө ысык жеткирилди.',
            'rating': 5
        },
        {
            'ru': 'Кофе отличный, но немного дороговато.',
            'en': 'Great coffee, but a bit expensive.',
            'ky': 'Кофе мыкты, бирок бир аз кымбат.',
            'rating': 4
        },
        {
            'ru': 'Свежие продукты, всегда беру тут молоко и хлеб.',
            'en': 'Fresh products, always buy milk and bread here.',
            'ky': 'Жаңы азыктар, ар дайым сүт жана нан мындан алам.',
            'rating': 5
        },
        {
            'ru': 'Удобная аптека, всегда есть нужные лекарства.',
            'en': 'Convenient pharmacy, always have needed medicines.',
            'ky': 'Ыңгайлуу дарыкана, керектүү дарылар ар дайым бар.',
            'rating': 5
        },
        {
            'ru': 'Большой выбор товаров, хорошие цены.',
            'en': 'Large selection of goods, good prices.',
            'ky': 'Товарлардын чоң тандоосу, жакшы баалар.',
            'rating': 4
        },
        {
            'ru': 'Пицца очень вкусная! Заказываю регулярно.',
            'en': 'Pizza is very tasty! Order regularly.',
            'ky': 'Пицца абдан даамдуу! Үзгүлтүксүз заказ берем.',
            'rating': 5
        },
        {
            'ru': 'Лучшие донеры в Бишкеке! Рекомендую.',
            'en': 'Best doners in Bishkek! Recommend.',
            'ky': 'Бишкектеги эң мыкты донерлер! Сунуштайм.',
            'rating': 5
        },
    ]

    courier_reviews = [
        {
            'ru': 'Курьер вежливый, доставил заказ очень быстро.',
            'en': 'Courier polite, delivered order very quickly.',
            'ky': 'Курьер сылык, заказды абдан тез жеткирди.',
            'rating': 5
        },
        {
            'ru': 'Все отлично, еда была горячая!',
            'en': 'Everything is great, food was hot!',
            'ky': 'Баары мыкты, тамак ысык болчу!',
            'rating': 5
        },
        {
            'ru': 'Немного опоздал, но предупредил заранее.',
            'en': 'A bit late, but warned in advance.',
            'ky': 'Бир аз кеч калды, бирок алдын ала эскертти.',
            'rating': 4
        },
        {
            'ru': 'Профессиональный курьер, всё на высшем уровне!',
            'en': 'Professional courier, everything at the highest level!',
            'ky': 'Профессионал курьер, баары эң жогорку деңгээлде!',
            'rating': 5
        },
        {
            'ru': 'Приятный молодой человек, спасибо!',
            'en': 'Nice young man, thank you!',
            'ky': 'Жагымдуу жигит, рахмат!',
            'rating': 5
        },
    ]

    # Store reviews
    for i in range(min(8, len(clients))):
        Review.objects.create(
            client=clients[i % len(clients)],
            store=stores[i % len(stores)],
            rating=store_reviews[i]['rating'],
            text=store_reviews[i]['ru'],
            text_ru=store_reviews[i]['ru'],
            text_en=store_reviews[i]['en'],
            text_ky=store_reviews[i]['ky']
        )

    # Courier reviews
    for i in range(5):
        Review.objects.create(
            client=clients[i],
            courier=couriers[i],
            rating=courier_reviews[i]['rating'],
            text=courier_reviews[i]['ru'],
            text_ru=courier_reviews[i]['ru'],
            text_en=courier_reviews[i]['en'],
            text_ky=courier_reviews[i]['ky']
        )

    print('✓ Создано 13 отзывов (8 на магазины, 5 на курьеров)')


def main():
    """Main function to populate database"""
    print('=' * 60)
    print('ЗАПОЛНЕНИЕ БАЗЫ ДАННЫХ BOOKING_APP')
    print('=' * 60)

    # Clear data
    clear_data()

    # Create data
    users = create_users()
    categories = create_categories()
    stores = create_stores(categories, users['owners'])
    create_contacts(stores)
    create_addresses(stores)
    menus = create_menus(stores)
    products = create_products(menus)
    orders = create_orders(users['clients'], users['couriers'], products)
    create_courier_assignments(users['couriers'], orders)
    create_reviews(users['clients'], stores, users['couriers'])

    print('=' * 60)
    print('✅ БАЗА ДАННЫХ УСПЕШНО ЗАПОЛНЕНА!')
    print('=' * 60)
    print('\n📊 Итого создано:')
    print(f'   - Пользователей: 18 (6 клиентов, 5 владельцев, 7 курьеров)')
    print(f'   - Категорий: 6')
    print(f'   - Магазинов: 10 (Фараон, KFC, Sierra Coffee, Глобус и др.)')
    print(f'   - Контактов: 20')
    print(f'   - Адресов: 30')
    print(f'   - Меню: 30')
    print(f'   - Товаров: ~100 (шашлык, пицца, донеры, продукты)')
    print(f'   - Заказов: 6')
    print(f'   - Назначений курьеров: 5')
    print(f'   - Отзывов: 10')
    print('\n🔑 Логин/пароль для всех: username / password123')
    print('   Примеры: aibek_client, askar_owner, kanat_courier')
    print('\n🌐 Все данные на 3 языках: RU, EN, KY')
    print('=' * 60)


if __name__ == '__main__':
    main()