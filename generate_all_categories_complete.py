#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Генератор ВСЕХ категорий и карточек из СТРУКТУРА_КАРТОЧЕК.md
"""

import json
from translations_database import TRANSLATIONS, get_translation

# ========== КАТЕГОРИЯ 1: ЖИВОТНЫЕ ==========
ANIMALS_DATA = {
    "domestic_animals": [
        ("dog", "Собака"), ("cat", "Кошка"), ("hamster", "Хомяк"), ("parrot", "Попугай"),
        ("fish", "Рыбка"), ("rabbit", "Кролик"), ("guinea_pig", "Морская свинка"), ("turtle", "Черепаха")
    ],
    "wild_animals": [
        ("lion", "Лев"), ("tiger", "Тигр"), ("bear", "Медведь"), ("wolf", "Волк"),
        ("fox", "Лиса"), ("hare", "Заяц"), ("squirrel", "Белка"), ("hedgehog", "Ёж")
    ],
    "tropical_animals": [
        ("elephant", "Слон"), ("giraffe", "Жираф"), ("zebra", "Зебра"), ("monkey", "Обезьяна"),
        ("crocodile", "Крокодил"), ("hippopotamus", "Бегемот"), ("rhinoceros", "Носорог"), ("kangaroo", "Кенгуру")
    ],
    "water_animals": [
        ("dolphin", "Дельфин"), ("whale", "Кит"), ("shark", "Акула"), ("jellyfish", "Медуза"),
        ("starfish", "Морская звезда"), ("crab", "Краб"), ("octopus", "Осьминог"), ("seal", "Тюлень")
    ],
    "birds": [
        ("sparrow", "Воробей"), ("tit", "Синица"), ("crow", "Ворона"), ("pigeon", "Голубь"),
        ("woodpecker", "Дятел"), ("owl", "Сова"), ("eagle", "Орел"), ("pelican", "Пеликан")
    ],
    "insects": [
        ("butterfly", "Бабочка"), ("bee", "Пчела"), ("ant", "Муравей"), ("beetle", "Жук"),
        ("ladybug", "Божья коровка"), ("grasshopper", "Кузнечик"), ("dragonfly", "Стрекоза"), ("fly", "Муха")
    ]
}

# ========== КАТЕГОРИЯ 3: ЕДА ==========
FOOD_DATA = {
    "fruits": [
        ("apple", "Яблоко"), ("banana", "Банан"), ("orange", "Апельсин"), ("pear", "Груша"),
        ("grape", "Виноград"), ("strawberry", "Клубника"), ("watermelon", "Арбуз"), ("peach", "Персик")
    ],
    "vegetables": [
        ("carrot", "Морковь"), ("cucumber", "Огурец"), ("tomato", "Помидор"), ("cabbage", "Капуста"),
        ("potato", "Картофель"), ("beet", "Свекла"), ("onion", "Лук"), ("pepper", "Перец")
    ],
    "berries": [
        ("raspberry", "Малина"), ("blueberry", "Черника"), ("currant", "Смородина"),
        ("cherry", "Вишня"), ("blackberry", "Ежевика"), ("gooseberry", "Крыжовник")
    ],
    "dairy": [
        ("milk", "Молоко"), ("cheese", "Сыр"), ("yogurt", "Йогурт"), ("butter", "Масло"),
        ("sour_cream", "Сметана"), ("cottage_cheese", "Творог")
    ],
    "meat_fish": [
        ("chicken", "Курица"), ("beef", "Говядина"), ("fish", "Рыба"), ("sausage", "Колбаса")
    ],
    "sweets": [
        ("chocolate", "Шоколад"), ("candy", "Конфеты"), ("cake", "Торт"), ("ice_cream", "Мороженое"),
        ("cookie", "Печенье"), ("pastry", "Пирожное")
    ],
    "drinks": [
        ("water", "Вода"), ("juice", "Сок"), ("tea", "Чай"), ("coffee", "Кофе"),
        ("milk_drink", "Молоко"), ("lemonade", "Лимонад")
    ],
    "bakery": [
        ("bread", "Хлеб"), ("bun", "Булка"), ("loaf", "Батон"), ("croissant", "Круассан"),
        ("bagel", "Бублик"), ("pie", "Пирог")
    ]
}

# ========== КАТЕГОРИЯ 5: ТРАНСПОРТ ==========
TRANSPORT_DATA = {
    "city_transport": [
        ("bus", "Автобус"), ("trolleybus", "Троллейбус"), ("tram", "Трамвай"), ("metro", "Метро"),
        ("taxi", "Такси"), ("bicycle", "Велосипед")
    ],
    "exclusive_transport": [
        ("limousine", "Лимузин"), ("sports_car", "Спортивный автомобиль"), ("yacht", "Яхта"), ("private_plane", "Частный самолет")
    ],
    "service_transport": [
        ("police_car", "Полицейская машина"), ("fire_truck", "Пожарная машина"), ("ambulance", "Скорая помощь"),
        ("tow_truck", "Эвакуатор"), ("bulldozer", "Бульдозер"), ("excavator", "Экскаватор"), ("crane", "Кран")
    ],
    "water_air_transport": [
        ("airplane", "Самолет"), ("helicopter", "Вертолет"), ("ship", "Корабль"), ("boat", "Катер"),
        ("sailboat", "Лодка"), ("sailboat2", "Парусник")
    ],
    "railway_transport": [
        ("train", "Поезд"), ("electric_train", "Электричка"), ("tram2", "Трамвай"), ("metro2", "Метро")
    ]
}

# ========== КАТЕГОРИЯ 6: ЦВЕТА ==========
COLORS_DATA = [
    ("red", "Красный"), ("orange", "Оранжевый"), ("yellow", "Желтый"), ("green", "Зеленый"),
    ("light_blue", "Голубой"), ("blue", "Синий"), ("purple", "Фиолетовый"), ("pink", "Розовый"),
    ("brown", "Коричневый"), ("black", "Черный"), ("white", "Белый"), ("gray", "Серый")
]

# ========== КАТЕГОРИЯ 7: МАРКИ МАШИН ==========
CAR_BRANDS_DATA = [
    ("toyota", "Toyota"), ("bmw", "BMW"), ("mercedes", "Mercedes-Benz"), ("audi", "Audi"),
    ("volkswagen", "Volkswagen"), ("ford", "Ford"), ("chevrolet", "Chevrolet"), ("honda", "Honda"),
    ("nissan", "Nissan"), ("hyundai", "Hyundai"), ("kia", "Kia"), ("mazda", "Mazda"),
    ("lexus", "Lexus"), ("porsche", "Porsche"), ("ferrari", "Ferrari"), ("lamborghini", "Lamborghini"),
    ("tesla", "Tesla"), ("volvo", "Volvo"), ("lada", "Lada"), ("uaz", "UAZ")
]

# ========== КАТЕГОРИЯ 8: РАСТЕНИЯ ==========
PLANTS_DATA = {
    "flowers": [
        ("rose", "Роза"), ("tulip", "Тюльпан"), ("daisy", "Ромашка"), ("lily", "Лилия"),
        ("sunflower", "Подсолнух"), ("dandelion", "Одуванчик")
    ],
    "trees": [
        ("oak", "Дуб"), ("birch", "Береза"), ("pine", "Сосна"), ("spruce", "Ель"),
        ("maple", "Клен"), ("apple_tree", "Яблоня")
    ],
    "houseplants": [
        ("cactus", "Кактус"), ("ficus", "Фикус"), ("aloe", "Алоэ"), ("violet", "Фиалка"), ("geranium", "Герань")
    ],
    "bushes": [
        ("raspberry_bush", "Малина"), ("currant_bush", "Смородина"), ("rosehip", "Шиповник"), ("lilac", "Сирень")
    ]
}

# ========== КАТЕГОРИЯ 9: ПРОФЕССИИ ==========
PROFESSIONS_DATA = [
    ("doctor", "Врач"), ("teacher", "Учитель"), ("police", "Полицейский"), ("firefighter", "Пожарный"),
    ("cook", "Повар"), ("builder", "Строитель"), ("driver", "Водитель"), ("seller", "Продавец"),
    ("hairdresser", "Парикмахер"), ("artist", "Художник"), ("musician", "Музыкант"), ("programmer", "Программист"),
    ("cosmonaut", "Космонавт"), ("pilot", "Пилот"), ("sailor", "Моряк"), ("farmer", "Фермер"),
    ("veterinarian", "Ветеринар"), ("postman", "Почтальон")
]

# ========== КАТЕГОРИЯ 10: МЕДИЦИНА ==========
MEDICINE_DATA = {
    "body_parts": [
        ("head", "Голова"), ("hand", "Рука"), ("leg", "Нога"), ("stomach", "Живот"),
        ("back", "Спина"), ("shoulder", "Плечо"), ("knee", "Колено"), ("elbow", "Локоть"),
        ("finger", "Палец"), ("nose", "Нос"), ("eye", "Глаз"), ("ear", "Ухо"), ("mouth", "Рот")
    ],
    "hospital": [
        ("hospital", "Больница"), ("office", "Кабинет"), ("xray", "Рентген"), ("syringe", "Шприц"),
        ("pills", "Таблетки"), ("bandage", "Бинт"), ("thermometer", "Термометр"), ("stethoscope", "Стетоскоп")
    ],
    "doctors": [
        ("therapist", "Терапевт"), ("surgeon", "Хирург"), ("dentist", "Стоматолог"),
        ("pediatrician", "Педиатр"), ("ophthalmologist", "Окулист"), ("ent", "ЛОР")
    ]
}

# ========== КАТЕГОРИЯ 11: НА УЛИЦЕ ==========
OUTDOOR_DATA = {
    "garden": [
        ("tree", "Дерево"), ("flower", "Цветок"), ("grass", "Трава"), ("watering_can", "Лейка"),
        ("rake", "Грабли"), ("shovel", "Лопата"), ("fence", "Забор"), ("swing", "Качели"), ("sandbox", "Песочница")
    ],
    "city": [
        ("house", "Дом"), ("street", "Улица"), ("road", "Дорога"), ("traffic_light", "Светофор"),
        ("zebra", "Зебра"), ("shop", "Магазин"), ("park", "Парк"), ("fountain", "Фонтан"), ("bench", "Скамейка")
    ]
}

# ========== КАТЕГОРИЯ 12: ДОМ И БЫТ ==========
HOME_DATA = {
    "furniture": [
        ("table", "Стол"), ("chair", "Стул"), ("bed", "Кровать"), ("wardrobe", "Шкаф"),
        ("sofa", "Диван"), ("armchair", "Кресло"), ("shelf", "Полка"), ("nightstand", "Тумбочка")
    ],
    "toys": [
        ("ball", "Мяч"), ("doll", "Кукла"), ("toy_car", "Машинка"), ("teddy_bear", "Мишка"),
        ("pyramid", "Пирамидка"), ("constructor", "Конструктор")
    ],
    "clothes": [
        ("shirt", "Рубашка"), ("pants", "Штаны"), ("dress", "Платье"), ("skirt", "Юбка"),
        ("jacket", "Куртка"), ("coat", "Пальто"), ("hat", "Шапка"), ("scarf", "Шарф"), ("gloves", "Перчатки")
    ],
    "shoes": [
        ("shoes", "Туфли"), ("boots", "Ботинки"), ("sneakers", "Кроссовки"), ("sandals", "Сандалии"),
        ("slippers", "Тапочки"), ("boots2", "Сапоги")
    ],
    "tools": [
        ("hammer", "Молоток"), ("screwdriver", "Отвертка"), ("saw", "Пила"), ("drill", "Дрель"),
        ("nails", "Гвозди"), ("screws", "Шурупы"), ("key", "Ключ")
    ],
    "dishes": [
        ("plate", "Тарелка"), ("cup", "Чашка"), ("spoon", "Ложка"), ("fork", "Вилка"),
        ("knife", "Нож"), ("pot", "Кастрюля"), ("pan", "Сковорода"), ("kettle", "Чайник")
    ],
    "appliances": [
        ("refrigerator", "Холодильник"), ("stove", "Плита"), ("washing_machine", "Стиральная машина"),
        ("vacuum", "Пылесос"), ("microwave", "Микроволновка"), ("iron", "Утюг")
    ],
    "misc": [
        ("tv", "Телевизор"), ("phone", "Телефон"), ("clock", "Часы"), ("mirror", "Зеркало"),
        ("book", "Книга"), ("board_game", "Настольная игра")
    ]
}

def create_card(card_id, name_ru, image_path, sound_path=None):
    """Создать карточку"""
    card = {
        "id": card_id,
        "image": image_path,
        "translations": get_translation(name_ru)
    }
    if sound_path:
        card["sound"] = sound_path
    return card

def create_subcategory(subcat_id, name_ru, icon, cards_data):
    """Создать подкатегорию"""
    return {
        "id": subcat_id,
        "key": subcat_id,
        "icon": icon,
        "translations": get_translation(name_ru),
        "cards": cards_data
    }

def create_category(cat_id, name_ru, icon, subcategories=None, cards=None):
    """Создать категорию"""
    cat = {
        "id": cat_id,
        "key": cat_id,
        "icon": icon,
        "translations": get_translation(name_ru)
    }
    if subcategories:
        cat["hasSubcategories"] = True
        cat["subcategories"] = subcategories
    if cards:
        cat["hasSubcategories"] = False
        cat["cards"] = cards
    return cat

# Создание структуры данных
data = {
    "version": "2.0",
    "settings": {
        "availableLanguages": [
            {"code": "ru", "name": "Русский", "native": "Русский"},
            {"code": "en", "name": "English", "native": "English"},
            {"code": "es", "name": "Español", "native": "Español"},
            {"code": "es-MX", "name": "Español (México)", "native": "Español (México)"},
            {"code": "fr", "name": "Français", "native": "Français"},
            {"code": "de", "name": "Deutsch", "native": "Deutsch"},
            {"code": "it", "name": "Italiano", "native": "Italiano"},
            {"code": "tr", "name": "Türkçe", "native": "Türkçe"},
            {"code": "ar", "name": "العربية", "native": "العربية"},
            {"code": "he", "name": "עברית", "native": "עברית"},
            {"code": "hy", "name": "Հայերեն", "native": "Հայերեն"},
            {"code": "ka", "name": "ქართული", "native": "ქართული"},
            {"code": "pt", "name": "Português", "native": "Português"},
            {"code": "pl", "name": "Polski", "native": "Polski"},
            {"code": "cs", "name": "Čeština", "native": "Čeština"},
            {"code": "sr", "name": "Српски", "native": "Српски"},
            {"code": "kk", "name": "Қазақша", "native": "Қазақша"}
        ],
        "defaultCardLanguages": ["ru", "en", "es"],
        "defaultInterfaceLanguage": "ru"
    },
    "categories": []
}

print("Создание ВСЕХ категорий...")

# 1. ЖИВОТНЫЕ
print("  1. Животные (48 карточек)")
animals_subcats = []
for subcat_key, cards_list in ANIMALS_DATA.items():
    subcat_name = {
        "domestic_animals": "Домашние животные",
        "wild_animals": "Дикие животные",
        "tropical_animals": "Животные тёплых стран",
        "water_animals": "Водный мир",
        "birds": "Птицы",
        "insects": "Насекомые"
    }[subcat_key]
    
    cards = [create_card(cid, cname, f"images/animals/{cid}.png", f"sounds/{cid}.mp3" if cid in ["dog", "cat", "lion", "tiger"] else None) for cid, cname in cards_list]
    animals_subcats.append(create_subcategory(subcat_key, subcat_name, f"images/subcategories/{subcat_key}.png", cards))
data["categories"].append(create_category("animals", "Животные", "images/categories/animals_main.png", subcategories=animals_subcats))

# 3. ЕДА
print("  3. Еда")
food_subcats = []
for subcat_key, cards_list in FOOD_DATA.items():
    subcat_name = {
        "fruits": "Фрукты",
        "vegetables": "Овощи",
        "berries": "Ягоды",
        "dairy": "Молочные продукты",
        "meat_fish": "Мясо и рыба",
        "sweets": "Сладости",
        "drinks": "Напитки",
        "bakery": "Хлеб и выпечка"
    }[subcat_key]
    cards = [create_card(cid, cname, f"images/food/{cid}.png") for cid, cname in cards_list]
    food_subcats.append(create_subcategory(subcat_key, subcat_name, f"images/subcategories/{subcat_key}.png", cards))
data["categories"].append(create_category("food", "Еда", "images/categories/food_main.png", subcategories=food_subcats))

# 5. ТРАНСПОРТ
print("  5. Транспорт")
transport_subcats = []
for subcat_key, cards_list in TRANSPORT_DATA.items():
    subcat_name = {
        "city_transport": "Городской",
        "exclusive_transport": "Эксклюзивный",
        "service_transport": "Служебный и строительный",
        "water_air_transport": "Водный и воздушный",
        "railway_transport": "Железная дорога"
    }[subcat_key]
    cards = [create_card(cid, cname, f"images/transport/{cid}.png") for cid, cname in cards_list]
    transport_subcats.append(create_subcategory(subcat_key, subcat_name, f"images/subcategories/{subcat_key}.png", cards))
data["categories"].append(create_category("transport", "Транспорт", "images/categories/transport_main.png", subcategories=transport_subcats))

# 6. ЦВЕТА
print("  6. Цвета (12 карточек)")
colors_cards = [create_card(cid, cname, f"images/colors/{cid}.png") for cid, cname in COLORS_DATA]
data["categories"].append(create_category("colors", "Цвета", "images/categories/colors_main.png", cards=colors_cards))

# 7. МАРКИ МАШИН
print("  7. Марки машин (20 карточек)")
car_brands_cards = [create_card(cid, cname, f"images/car_brands/{cid}.png") for cid, cname in CAR_BRANDS_DATA]
data["categories"].append(create_category("car_brands", "Марки машин", "images/categories/car_brands_main.png", cards=car_brands_cards))

# 8. РАСТЕНИЯ
print("  8. Растения")
plants_subcats = []
for subcat_key, cards_list in PLANTS_DATA.items():
    subcat_name = {
        "flowers": "Цветы",
        "trees": "Деревья",
        "houseplants": "Комнатные растения",
        "bushes": "Кустарники"
    }[subcat_key]
    cards = [create_card(cid, cname, f"images/plants/{cid}.png") for cid, cname in cards_list]
    plants_subcats.append(create_subcategory(subcat_key, subcat_name, f"images/subcategories/{subcat_key}.png", cards))
data["categories"].append(create_category("plants", "Растения", "images/categories/plants_main.png", subcategories=plants_subcats))

# 9. ПРОФЕССИИ
print("  9. Профессии (18 карточек)")
professions_cards = [create_card(cid, cname, f"images/professions/{cid}.png") for cid, cname in PROFESSIONS_DATA]
data["categories"].append(create_category("professions", "Профессии", "images/categories/professions_main.png", cards=professions_cards))

# 10. МЕДИЦИНА
print("  10. Медицина")
medicine_subcats = []
for subcat_key, cards_list in MEDICINE_DATA.items():
    subcat_name = {
        "body_parts": "Части тела",
        "hospital": "В больнице",
        "doctors": "Врачи"
    }[subcat_key]
    cards = [create_card(cid, cname, f"images/medicine/{cid}.png") for cid, cname in cards_list]
    medicine_subcats.append(create_subcategory(subcat_key, subcat_name, f"images/subcategories/{subcat_key}.png", cards))
data["categories"].append(create_category("medicine", "Медицина", "images/categories/medicine_main.png", subcategories=medicine_subcats))

# 11. НА УЛИЦЕ
print("  11. На улице")
outdoor_subcats = []
for subcat_key, cards_list in OUTDOOR_DATA.items():
    subcat_name = {
        "garden": "В саду",
        "city": "В городе"
    }[subcat_key]
    cards = [create_card(cid, cname, f"images/outdoor/{cid}.png") for cid, cname in cards_list]
    outdoor_subcats.append(create_subcategory(subcat_key, subcat_name, f"images/subcategories/{subcat_key}.png", cards))
data["categories"].append(create_category("outdoor", "На улице", "images/categories/outdoor_main.png", subcategories=outdoor_subcats))

# 12. ДОМ И БЫТ
print("  12. Дом и быт")
home_subcats = []
for subcat_key, cards_list in HOME_DATA.items():
    subcat_name = {
        "furniture": "Мебель",
        "toys": "Игрушки",
        "clothes": "Одежда",
        "shoes": "Обувь",
        "tools": "Инструменты",
        "dishes": "Посуда",
        "appliances": "Приборы",
        "misc": "Разное"
    }[subcat_key]
    cards = [create_card(cid, cname, f"images/home/{cid}.png") for cid, cname in cards_list]
    home_subcats.append(create_subcategory(subcat_key, subcat_name, f"images/subcategories/{subcat_key}.png", cards))
data["categories"].append(create_category("home", "Дом и быт", "images/categories/home_main.png", subcategories=home_subcats))

# Сохранение
output_file = "app/src/main/assets/cards.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Статистика
total_cards = 0
total_subcats = 0
for cat in data["categories"]:
    if cat.get("hasSubcategories"):
        for subcat in cat.get("subcategories", []):
            total_cards += len(subcat.get("cards", []))
            total_subcats += 1
    else:
        total_cards += len(cat.get("cards", []))

print("\nГОТОВО!")
print(f"Категорий: {len(data['categories'])}")
print(f"Подкатегорий: {total_subcats}")
print(f"Карточек: {total_cards}")
print(f"Языков: 17")
print(f"Переводов: {total_cards * 17}")

