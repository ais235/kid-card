#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для генерации полного cards.json со всеми карточками и переводами на 17 языков
"""

import json

# Словарь переводов для всех языков
LANGUAGES = {
    "ru": "Русский",
    "en": "English",
    "es": "Español",
    "es-MX": "Español (México)",
    "fr": "Français",
    "de": "Deutsch",
    "it": "Italiano",
    "tr": "Türkçe",
    "ar": "العربية",
    "he": "עברית",
    "hy": "Հայերեն",
    "ka": "ქართული",
    "pt": "Português",
    "pl": "Polski",
    "cs": "Čeština",
    "sr": "Српски",
    "kk": "Қазақша"
}

# Базовые переводы (расширяемые)
TRANSLATIONS = {
    # Домашние животные
    "Собака": {"en": "Dog", "es": "Perro", "es-MX": "Perro", "fr": "Chien", "de": "Hund", "it": "Cane", "tr": "Köpek", "ar": "كلب", "he": "כלב", "hy": "Շուն", "ka": "ძაღლი", "pt": "Cachorro", "pl": "Pies", "cs": "Pes", "sr": "Пас", "kk": "Ит"},
    "Кошка": {"en": "Cat", "es": "Gato", "es-MX": "Gato", "fr": "Chat", "de": "Katze", "it": "Gatto", "tr": "Kedi", "ar": "قطة", "he": "חתול", "hy": "Կատու", "ka": "კატა", "pt": "Gato", "pl": "Kot", "cs": "Kočka", "sr": "Мачка", "kk": "Мысық"},
    "Хомяк": {"en": "Hamster", "es": "Hámster", "es-MX": "Hámster", "fr": "Hamster", "de": "Hamster", "it": "Criceto", "tr": "Hamster", "ar": "هامستر", "he": "אוגר", "hy": "Համստեր", "ka": "ზაზუნა", "pt": "Hamster", "pl": "Chomik", "cs": "Křeček", "sr": "Хрчак", "kk": "Хомяк"},
    "Попугай": {"en": "Parrot", "es": "Loro", "es-MX": "Loro", "fr": "Perroquet", "de": "Papagei", "it": "Pappagallo", "tr": "Papağan", "ar": "ببغاء", "he": "תוכי", "hy": "Թութակ", "ka": "თუთიყუში", "pt": "Papagaio", "pl": "Papuga", "cs": "Papoušek", "sr": "Папагај", "kk": "Тотықұс"},
    "Рыбка": {"en": "Fish", "es": "Pez", "es-MX": "Pez", "fr": "Poisson", "de": "Fisch", "it": "Pesce", "tr": "Balık", "ar": "سمكة", "he": "דג", "hy": "Ձուկ", "ka": "თევზი", "pt": "Peixe", "pl": "Ryba", "cs": "Ryba", "sr": "Риба", "kk": "Балық"},
    "Кролик": {"en": "Rabbit", "es": "Conejo", "es-MX": "Conejo", "fr": "Lapin", "de": "Kaninchen", "it": "Coniglio", "tr": "Tavşan", "ar": "أرنب", "he": "ארנב", "hy": "Ճագար", "ka": "კურდღელი", "pt": "Coelho", "pl": "Królik", "cs": "Králík", "sr": "Зец", "kk": "Қоян"},
    "Морская свинка": {"en": "Guinea Pig", "es": "Cobaya", "es-MX": "Cobaya", "fr": "Cochon d'Inde", "de": "Meerschweinchen", "it": "Cavia", "tr": "Kobay", "ar": "خنزير غينيا", "he": "שרקן", "hy": "Ծովախոզուկ", "ka": "ზღვის გოჭი", "pt": "Porquinho-da-índia", "pl": "Świnka morska", "cs": "Morče", "sr": "Заморче", "kk": "Теңіз шошқасы"},
    "Черепаха": {"en": "Turtle", "es": "Tortuga", "es-MX": "Tortuga", "fr": "Tortue", "de": "Schildkröte", "it": "Tartaruga", "tr": "Kaplumbağa", "ar": "سلحفاة", "he": "צב", "hy": "Կրիա", "ka": "კუ", "pt": "Tartaruga", "pl": "Żółw", "cs": "Želva", "sr": "Корњача", "kk": "Тасбақа"},
    
    # Дикие животные
    "Лев": {"en": "Lion", "es": "León", "es-MX": "León", "fr": "Lion", "de": "Löwe", "it": "Leone", "tr": "Aslan", "ar": "أسد", "he": "אריה", "hy": "Առյուծ", "ka": "ლომი", "pt": "Leão", "pl": "Lew", "cs": "Lev", "sr": "Лав", "kk": "Арыстан"},
    "Тигр": {"en": "Tiger", "es": "Tigre", "es-MX": "Tigre", "fr": "Tigre", "de": "Tiger", "it": "Tigre", "tr": "Kaplan", "ar": "نمر", "he": "נמר", "hy": "Վագր", "ka": "ვეფხვი", "pt": "Tigre", "pl": "Tygrys", "cs": "Tygr", "sr": "Тигар", "kk": "Жолбарыс"},
    "Медведь": {"en": "Bear", "es": "Oso", "es-MX": "Oso", "fr": "Ours", "de": "Bär", "it": "Orso", "tr": "Ayı", "ar": "دب", "he": "דוב", "hy": "Արջ", "ka": "დათვი", "pt": "Urso", "pl": "Niedźwiedź", "cs": "Medvěd", "sr": "Медвед", "kk": "Аю"},
    "Волк": {"en": "Wolf", "es": "Lobo", "es-MX": "Lobo", "fr": "Loup", "de": "Wolf", "it": "Lupo", "tr": "Kurt", "ar": "ذئب", "he": "זאב", "hy": "Գայլ", "ka": "მგელი", "pt": "Lobo", "pl": "Wilk", "cs": "Vlk", "sr": "Вук", "kk": "Қасқыр"},
    "Лиса": {"en": "Fox", "es": "Zorro", "es-MX": "Zorro", "fr": "Renard", "de": "Fuchs", "it": "Volpe", "tr": "Tilki", "ar": "ثعلب", "he": "שועל", "hy": "Աղվես", "ka": "მელა", "pt": "Raposa", "pl": "Lis", "cs": "Liška", "sr": "Лисица", "kk": "Түлкі"},
    "Заяц": {"en": "Hare", "es": "Liebre", "es-MX": "Liebre", "fr": "Lièvre", "de": "Hase", "it": "Lepre", "tr": "Tavşan", "ar": "أرنب بري", "he": "ארנבת", "hy": "Նապաստակ", "ka": "კურდღელი", "pt": "Lebre", "pl": "Zając", "cs": "Zajíc", "sr": "Зец", "kk": "Қоян"},
    "Белка": {"en": "Squirrel", "es": "Ardilla", "es-MX": "Ardilla", "fr": "Écureuil", "de": "Eichhörnchen", "it": "Scoiattolo", "tr": "Sincap", "ar": "سنجاب", "he": "סנאי", "hy": "Սկյուռ", "ka": "ციყვი", "pt": "Esquilo", "pl": "Wiewiórka", "cs": "Veverka", "sr": "Веверица", "kk": "Тиін"},
    "Ёж": {"en": "Hedgehog", "es": "Erizo", "es-MX": "Erizo", "fr": "Hérisson", "de": "Igel", "it": "Riccio", "tr": "Kirpi", "ar": "قنفذ", "he": "קיפוד", "hy": "Ոզնի", "ka": "ზღარბი", "pt": "Ouriço", "pl": "Jeż", "cs": "Ježek", "sr": "Јеж", "kk": "Кірпі"},
    
    # Категории
    "Животные": {"en": "Animals", "es": "Animales", "es-MX": "Animales", "fr": "Animaux", "de": "Tiere", "it": "Animali", "tr": "Hayvanlar", "ar": "حيوانات", "he": "חיות", "hy": "Կենդանիններ", "ka": "ცხოველები", "pt": "Animais", "pl": "Zwierzęta", "cs": "Zvířata", "sr": "Животиње", "kk": "Жануарлар"},
    "Домашние животные": {"en": "Domestic Animals", "es": "Animales Domésticos", "es-MX": "Animales Domésticos", "fr": "Animaux Domestiques", "de": "Haustiere", "it": "Animali Domestici", "tr": "Evcil Hayvanlar", "ar": "حيوانات أليفة", "he": "חיות בית", "hy": "Տնային կենդանիններ", "ka": "შინაური ცხოველები", "pt": "Animais Domésticos", "pl": "Zwierzęta Domowe", "cs": "Domácí Zvířata", "sr": "Домаће животиње", "kk": "Үй жануарлары"},
    "Дикие животные": {"en": "Wild Animals", "es": "Animales Salvajes", "es-MX": "Animales Salvajes", "fr": "Animaux Sauvages", "de": "Wilde Tiere", "it": "Animali Selvatici", "tr": "Vahşi Hayvanlar", "ar": "حيوانات برية", "he": "חיות בר", "hy": "Վայրի կենդանիններ", "ka": "ველური ცხოველები", "pt": "Animais Selvagens", "pl": "Dzikie Zwierzęta", "cs": "Divoká Zvířata", "sr": "Дивље животиње", "kk": "Жабайы жануарлар"},
}

def get_translation(russian_word):
    """Получить переводы слова на все языки"""
    if russian_word in TRANSLATIONS:
        trans = {"ru": russian_word}
        trans.update(TRANSLATIONS[russian_word])
        return trans
    else:
        # Если перевода нет, используем русское слово для всех языков
        return {lang: russian_word for lang in LANGUAGES.keys()}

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

# Генерация полной структуры
data = {
    "version": "2.0",
    "settings": {
        "availableLanguages": [
            {"code": code, "name": LANGUAGES[code], "native": LANGUAGES[code]}
            for code in LANGUAGES.keys()
        ],
        "defaultCardLanguages": ["ru", "en", "es"],
        "defaultInterfaceLanguage": "ru"
    },
    "categories": []
}

# Категория 1: Животные
animals_category = {
    "id": "animals",
    "key": "animals",
    "icon": "images/categories/animals_main.png",
    "translations": get_translation("Животные"),
    "hasSubcategories": True,
    "subcategories": [
        {
            "id": "domestic_animals",
            "key": "domestic_animals",
            "icon": "images/subcategories/domestic_animals.png",
            "translations": get_translation("Домашние животные"),
            "cards": [
                create_card("dog", "Собака", "images/animals/dog.png", "sounds/dog.mp3"),
                create_card("cat", "Кошка", "images/animals/cat.png", "sounds/cat.mp3"),
                create_card("hamster", "Хомяк", "images/animals/hamster.png"),
                create_card("parrot", "Попугай", "images/animals/parrot.png", "sounds/parrot.mp3"),
                create_card("fish", "Рыбка", "images/animals/fish.png"),
                create_card("rabbit", "Кролик", "images/animals/rabbit.png"),
                create_card("guinea_pig", "Морская свинка", "images/animals/guinea_pig.png"),
                create_card("turtle", "Черепаха", "images/animals/turtle.png"),
            ]
        },
        {
            "id": "wild_animals",
            "key": "wild_animals",
            "icon": "images/subcategories/wild_animals.png",
            "translations": get_translation("Дикие животные"),
            "cards": [
                create_card("lion", "Лев", "images/animals/lion.png", "sounds/lion.mp3"),
                create_card("tiger", "Тигр", "images/animals/tiger.png", "sounds/tiger.mp3"),
                create_card("bear", "Медведь", "images/animals/bear.png", "sounds/bear.mp3"),
                create_card("wolf", "Волк", "images/animals/wolf.png", "sounds/wolf.mp3"),
                create_card("fox", "Лиса", "images/animals/fox.png"),
                create_card("hare", "Заяц", "images/animals/hare.png"),
                create_card("squirrel", "Белка", "images/animals/squirrel.png"),
                create_card("hedgehog", "Ёж", "images/animals/hedgehog.png"),
            ]
        }
    ]
}

data["categories"].append(animals_category)

# Сохранение в файл
output_file = "app/src/main/assets/cards.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ Файл {output_file} успешно создан!")
print(f"📊 Категорий: {len(data['categories'])}")
print(f"📊 Языков: {len(data['settings']['availableLanguages'])}")
total_cards = sum(len(sub["cards"]) for cat in data["categories"] if cat.get("hasSubcategories") for sub in cat["subcategories"])
print(f"📊 Карточек: {total_cards}")

