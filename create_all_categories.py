#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Создание ВСЕХ категорий и карточек из СТРУКТУРА_КАРТОЧЕК.md
"""

import json
from translations_database import TRANSLATIONS, get_translation

# Полный список ВСЕХ карточек по категориям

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

# ========== КАТЕГОРИЯ 6: ЦВЕТА (без подкатегорий) ==========
COLORS_DATA = [
    ("red", "Красный"), ("orange", "Оранжевый"), ("yellow", "Желтый"), ("green", "Зеленый"),
    ("light_blue", "Голубой"), ("blue", "Синий"), ("purple", "Фиолетовый"), ("pink", "Розовый"),
    ("brown", "Коричневый"), ("black", "Черный"), ("white", "Белый"), ("gray", "Серый")
]

# ========== КАТЕГОРИЯ 7: МАРКИ МАШИН (без подкатегорий) ==========
CAR_BRANDS_DATA = [
    ("toyota", "Toyota"), ("bmw", "BMW"), ("mercedes", "Mercedes-Benz"), ("audi", "Audi"),
    ("volkswagen", "Volkswagen"), ("ford", "Ford"), ("chevrolet", "Chevrolet"), ("honda", "Honda"),
    ("nissan", "Nissan"), ("hyundai", "Hyundai"), ("kia", "Kia"), ("mazda", "Mazda"),
    ("lexus", "Lexus"), ("porsche", "Porsche"), ("ferrari", "Ferrari"), ("lamborghini", "Lamborghini"),
    ("tesla", "Tesla"), ("volvo", "Volvo"), ("lada", "Lada"), ("uaz", "UAZ")
]

# ========== КАТЕГОРИЯ 9: ПРОФЕССИИ (без подкатегорий) ==========
PROFESSIONS_DATA = [
    ("doctor", "Врач"), ("teacher", "Учитель"), ("police", "Полицейский"), ("firefighter", "Пожарный"),
    ("cook", "Повар"), ("builder", "Строитель"), ("driver", "Водитель"), ("seller", "Продавец"),
    ("hairdresser", "Парикмахер"), ("artist", "Художник"), ("musician", "Музыкант"), ("programmer", "Программист"),
    ("cosmonaut", "Космонавт"), ("pilot", "Пилот"), ("sailor", "Моряк"), ("farmer", "Фермер"),
    ("veterinarian", "Ветеринар"), ("postman", "Почтальон")
]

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

# 6. ЦВЕТА
print("  6. Цвета (12 карточек)")
colors_cards = [create_card(cid, cname, f"images/colors/{cid}.png") for cid, cname in COLORS_DATA]
data["categories"].append(create_category("colors", "Цвета", "images/categories/colors_main.png", cards=colors_cards))

# 7. МАРКИ МАШИН
print("  7. Марки машин (20 карточек)")
car_brands_cards = [create_card(cid, cname, f"images/car_brands/{cid}.png") for cid, cname in CAR_BRANDS_DATA]
data["categories"].append(create_category("car_brands", "Марки машин", "images/categories/car_brands_main.png", cards=car_brands_cards))

# 9. ПРОФЕССИИ
print("  9. Профессии (18 карточек)")
professions_cards = [create_card(cid, cname, f"images/professions/{cid}.png") for cid, cname in PROFESSIONS_DATA]
data["categories"].append(create_category("professions", "Профессии", "images/categories/professions_main.png", cards=professions_cards))

# Сохранение
output_file = "app/src/main/assets/cards.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Статистика
total_cards = 0
for cat in data["categories"]:
    if cat.get("hasSubcategories"):
        for subcat in cat.get("subcategories", []):
            total_cards += len(subcat.get("cards", []))
    else:
        total_cards += len(cat.get("cards", []))

print("\nГОТОВО!")
print(f"Категорий: {len(data['categories'])}")
print(f"Карточек: {total_cards}")
print(f"Языков: 17")
print(f"Переводов: {total_cards * 17}")

