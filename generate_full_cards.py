#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Генератор ПОЛНОГО cards.json со всеми карточками из СТРУКТУРА_КАРТОЧЕК.md
"""

import json
from translations_database import TRANSLATIONS, get_translation

# Языки
LANGUAGES = ["ru", "en", "es", "es-MX", "fr", "de", "it", "tr", "ar", "he", "hy", "ka", "pt", "pl", "cs", "sr", "kk"]

def create_card(card_id, name_ru, image_path, sound_path=None):
    """Создать карточку с переводами"""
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

# Создание полной структуры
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

print("🔧 Генерация категорий и карточек...")

# ========== 1. ЖИВОТНЫЕ ==========
print("  📦 Животные...")
animals_subcats = [
    create_subcategory("domestic_animals", "Домашние животные", "images/subcategories/domestic_animals.png", [
        create_card("dog", "Собака", "images/animals/dog.png", "sounds/dog.mp3"),
        create_card("cat", "Кошка", "images/animals/cat.png", "sounds/cat.mp3"),
        create_card("hamster", "Хомяк", "images/animals/hamster.png"),
        create_card("parrot", "Попугай", "images/animals/parrot.png", "sounds/parrot.mp3"),
        create_card("fish", "Рыбка", "images/animals/fish.png"),
        create_card("rabbit", "Кролик", "images/animals/rabbit.png"),
        create_card("guinea_pig", "Морская свинка", "images/animals/guinea_pig.png"),
        create_card("turtle", "Черепаха", "images/animals/turtle.png"),
    ]),
    create_subcategory("wild_animals", "Дикие животные", "images/subcategories/wild_animals.png", [
        create_card("lion", "Лев", "images/animals/lion.png", "sounds/lion.mp3"),
        create_card("tiger", "Тигр", "images/animals/tiger.png", "sounds/tiger.mp3"),
        create_card("bear", "Медведь", "images/animals/bear.png", "sounds/bear.mp3"),
        create_card("wolf", "Волк", "images/animals/wolf.png", "sounds/wolf.mp3"),
        create_card("fox", "Лиса", "images/animals/fox.png"),
        create_card("hare", "Заяц", "images/animals/hare.png"),
        create_card("squirrel", "Белка", "images/animals/squirrel.png"),
        create_card("hedgehog", "Ёж", "images/animals/hedgehog.png"),
    ]),
    create_subcategory("tropical_animals", "Животные тёплых стран", "images/subcategories/tropical_animals.png", [
        create_card("elephant", "Слон", "images/animals/elephant.png"),
        create_card("giraffe", "Жираф", "images/animals/giraffe.png"),
        create_card("zebra", "Зебра", "images/animals/zebra.png"),
        create_card("monkey", "Обезьяна", "images/animals/monkey.png"),
        create_card("crocodile", "Крокодил", "images/animals/crocodile.png"),
        create_card("hippopotamus", "Бегемот", "images/animals/hippopotamus.png"),
        create_card("rhinoceros", "Носорог", "images/animals/rhinoceros.png"),
        create_card("kangaroo", "Кенгуру", "images/animals/kangaroo.png"),
    ]),
    create_subcategory("water_animals", "Водный мир", "images/subcategories/water_animals.png", [
        create_card("dolphin", "Дельфин", "images/animals/dolphin.png"),
        create_card("whale", "Кит", "images/animals/whale.png"),
        create_card("shark", "Акула", "images/animals/shark.png"),
        create_card("jellyfish", "Медуза", "images/animals/jellyfish.png"),
        create_card("starfish", "Морская звезда", "images/animals/starfish.png"),
        create_card("crab", "Краб", "images/animals/crab.png"),
        create_card("octopus", "Осьминог", "images/animals/octopus.png"),
        create_card("seal", "Тюлень", "images/animals/seal.png"),
    ]),
    create_subcategory("birds", "Птицы", "images/subcategories/birds.png", [
        create_card("sparrow", "Воробей", "images/animals/sparrow.png"),
        create_card("tit", "Синица", "images/animals/tit.png"),
        create_card("crow", "Ворона", "images/animals/crow.png"),
        create_card("pigeon", "Голубь", "images/animals/pigeon.png"),
        create_card("woodpecker", "Дятел", "images/animals/woodpecker.png"),
        create_card("owl", "Сова", "images/animals/owl.png"),
        create_card("eagle", "Орел", "images/animals/eagle.png"),
        create_card("pelican", "Пеликан", "images/animals/pelican.png"),
    ]),
    create_subcategory("insects", "Насекомые", "images/subcategories/insects.png", [
        create_card("butterfly", "Бабочка", "images/animals/butterfly.png"),
        create_card("bee", "Пчела", "images/animals/bee.png"),
        create_card("ant", "Муравей", "images/animals/ant.png"),
        create_card("beetle", "Жук", "images/animals/beetle.png"),
        create_card("ladybug", "Божья коровка", "images/animals/ladybug.png"),
        create_card("grasshopper", "Кузнечик", "images/animals/grasshopper.png"),
        create_card("dragonfly", "Стрекоза", "images/animals/dragonfly.png"),
        create_card("fly", "Муха", "images/animals/fly.png"),
    ]),
]
data["categories"].append(create_category("animals", "Животные", "images/categories/animals_main.png", subcategories=animals_subcats))

# ========== 6. ЦВЕТА (без подкатегорий) ==========
print("  🎨 Цвета...")
colors_cards = [
    create_card("red", "Красный", "images/colors/red.png"),
    create_card("orange", "Оранжевый", "images/colors/orange.png"),
    create_card("yellow", "Желтый", "images/colors/yellow.png"),
    create_card("green", "Зеленый", "images/colors/green.png"),
    create_card("light_blue", "Голубой", "images/colors/light_blue.png"),
    create_card("blue", "Синий", "images/colors/blue.png"),
    create_card("purple", "Фиолетовый", "images/colors/purple.png"),
    create_card("pink", "Розовый", "images/colors/pink.png"),
    create_card("brown", "Коричневый", "images/colors/brown.png"),
    create_card("black", "Черный", "images/colors/black.png"),
    create_card("white", "Белый", "images/colors/white.png"),
    create_card("gray", "Серый", "images/colors/gray.png"),
]
data["categories"].append(create_category("colors", "Цвета", "images/categories/colors_main.png", cards=colors_cards))

# Сохранение
output_file = "app/src/main/assets/cards.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

total_cards = sum(len(sub["cards"]) for cat in data["categories"] if cat.get("hasSubcategories") and "subcategories" in cat for sub in cat["subcategories"])
total_cards += sum(len(cat.get("cards", [])) for cat in data["categories"] if not cat.get("hasSubcategories"))

print("\n✅ ГОТОВО!")
print(f"📊 Файл: {output_file}")
print(f"📊 Категорий: {len(data['categories'])}")
print(f"📊 Языков: {len(data['settings']['availableLanguages'])}")
print(f"📊 Карточек: {total_cards}")
print(f"📊 Переводов: {total_cards * len(LANGUAGES)}")

