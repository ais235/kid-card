#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
База данных переводов для всех карточек на 17 языков
"""

# ОГРОМНЫЙ словарь переводов
# Формат: "Русское слово": {"код_языка": "перевод", ...}

TRANSLATIONS = {
    # ========== КАТЕГОРИИ ==========
    "Животные": {
        "en": "Animals", "es": "Animales", "es-MX": "Animales",
        "fr": "Animaux", "de": "Tiere", "it": "Animali", "tr": "Hayvanlar",
        "ar": "حيوانات", "he": "חיות", "hy": "Կենդանիններ", "ka": "ცხოველები",
        "pt": "Animais", "pl": "Zwierzęta", "cs": "Zvířata", "sr": "Животиње", "kk": "Жануарлар"
    },
    "Еда": {
        "en": "Food", "es": "Comida", "es-MX": "Comida",
        "fr": "Nourriture", "de": "Essen", "it": "Cibo", "tr": "Yemek",
        "ar": "طعام", "he": "אוכל", "hy": "Սնունդ", "ka": "საჭმელი",
        "pt": "Comida", "pl": "Jedzenie", "cs": "Jídlo", "sr": "Храна", "kk": "Тамақ"
    },
    "Транспорт": {
        "en": "Transport", "es": "Transporte", "es-MX": "Transporte",
        "fr": "Transport", "de": "Transport", "it": "Trasporto", "tr": "Ulaşım",
        "ar": "نقل", "he": "תחבורה", "hy": "Տրանսպորտ", "ka": "ტრანსპორტი",
        "pt": "Transporte", "pl": "Transport", "cs": "Doprava", "sr": "Транспорт", "kk": "Көлік"
    },
    "Цвета": {
        "en": "Colors", "es": "Colores", "es-MX": "Colores",
        "fr": "Couleurs", "de": "Farben", "it": "Colori", "tr": "Renkler",
        "ar": "ألوان", "he": "צבעים", "hy": "Գույներ", "ka": "ფერები",
        "pt": "Cores", "pl": "Kolory", "cs": "Barvy", "sr": "Боје", "kk": "Түстер"
    },
    
    # ========== ПОДКАТЕГОРИИ ЖИВОТНЫХ ==========
    "Домашние животные": {
        "en": "Domestic Animals", "es": "Animales Domésticos", "es-MX": "Animales Domésticos",
        "fr": "Animaux Domestiques", "de": "Haustiere", "it": "Animali Domestici", "tr": "Evcil Hayvanlar",
        "ar": "حيوانات أليفة", "he": "חיות בית", "hy": "Տնային կենդանիններ", "ka": "შინაური ცხოველები",
        "pt": "Animais Domésticos", "pl": "Zwierzęta Domowe", "cs": "Domácí Zvířata", "sr": "Домаће животиње", "kk": "Үй жануарлары"
    },
    "Дикие животные": {
        "en": "Wild Animals", "es": "Animales Salvajes", "es-MX": "Animales Salvajes",
        "fr": "Animaux Sauvages", "de": "Wilde Tiere", "it": "Animali Selvatici", "tr": "Vahşi Hayvanlar",
        "ar": "حيوانات برية", "he": "חיות בר", "hy": "Վայրի կենդանիններ", "ka": "ველური ცხოველები",
        "pt": "Animais Selvagens", "pl": "Dzikie Zwierzęta", "cs": "Divoká Zvířata", "sr": "Дивље животиње", "kk": "Жабайы жануарлар"
    },
    "Животные тёплых стран": {
        "en": "Tropical Animals", "es": "Animales Tropicales", "es-MX": "Animales Tropicales",
        "fr": "Animaux Tropicaux", "de": "Tropische Tiere", "it": "Animali Tropicali", "tr": "Tropikal Hayvanlar",
        "ar": "حيوانات استوائية", "he": "חיות טרופיות", "hy": "Արևադարձային կենդանիններ", "ka": "ტროპიკული ცხოველები",
        "pt": "Animais Tropicais", "pl": "Zwierzęta Tropikalne", "cs": "Tropická Zvířata", "sr": "Тропске животиње", "kk": "Тропикалық жануарлар"
    },
    "Водный мир": {
        "en": "Water World", "es": "Mundo Acuático", "es-MX": "Mundo Acuático",
        "fr": "Monde Aquatique", "de": "Wasserwelt", "it": "Mondo Acquatico", "tr": "Su Dünyası",
        "ar": "عالم مائي", "he": "עולם מימי", "hy": "Ջրային աշխարհ", "ka": "წყლის სამყარო",
        "pt": "Mundo Aquático", "pl": "Świat Wodny", "cs": "Vodní Svět", "sr": "Водени свет", "kk": "Су әлемі"
    },
    "Птицы": {
        "en": "Birds", "es": "Pájaros", "es-MX": "Pájaros",
        "fr": "Oiseaux", "de": "Vögel", "it": "Uccelli", "tr": "Kuşlar",
        "ar": "طيور", "he": "ציפורים", "hy": "Թռչուններ", "ka": "ფრინველები",
        "pt": "Pássaros", "pl": "Ptaki", "cs": "Ptáci", "sr": "Птице", "kk": "Құстар"
    },
    "Насекомые": {
        "en": "Insects", "es": "Insectos", "es-MX": "Insectos",
        "fr": "Insectes", "de": "Insekten", "it": "Insetti", "tr": "Böcekler",
        "ar": "حشرات", "he": "חרקים", "hy": "Միջատներ", "ka": "მწერები",
        "pt": "Insetos", "pl": "Owady", "cs": "Hmyz", "sr": "Инсекти", "kk": "Жәндіктер"
    },
    
    # ========== ДОМАШНИЕ ЖИВОТНЫЕ ==========
    "Собака": {
        "en": "Dog", "es": "Perro", "es-MX": "Perro",
        "fr": "Chien", "de": "Hund", "it": "Cane", "tr": "Köpek",
        "ar": "كلب", "he": "כלב", "hy": "Շուն", "ka": "ძაღლი",
        "pt": "Cachorro", "pl": "Pies", "cs": "Pes", "sr": "Пас", "kk": "Ит"
    },
    "Кошка": {
        "en": "Cat", "es": "Gato", "es-MX": "Gato",
        "fr": "Chat", "de": "Katze", "it": "Gatto", "tr": "Kedi",
        "ar": "قطة", "he": "חתול", "hy": "Կատու", "ka": "კატა",
        "pt": "Gato", "pl": "Kot", "cs": "Kočka", "sr": "Мачка", "kk": "Мысық"
    },
    "Хомяк": {
        "en": "Hamster", "es": "Hámster", "es-MX": "Hámster",
        "fr": "Hamster", "de": "Hamster", "it": "Criceto", "tr": "Hamster",
        "ar": "هامستر", "he": "אוגר", "hy": "Համստեր", "ka": "ზაზუნა",
        "pt": "Hamster", "pl": "Chomik", "cs": "Křeček", "sr": "Хрчак", "kk": "Хомяк"
    },
    "Попугай": {
        "en": "Parrot", "es": "Loro", "es-MX": "Loro",
        "fr": "Perroquet", "de": "Papagei", "it": "Pappagallo", "tr": "Papağan",
        "ar": "ببغاء", "he": "תוכי", "hy": "Թութակ", "ka": "თუთიყუში",
        "pt": "Papagaio", "pl": "Papuga", "cs": "Papoušek", "sr": "Папагај", "kk": "Тотықұс"
    },
    "Рыбка": {
        "en": "Fish", "es": "Pez", "es-MX": "Pez",
        "fr": "Poisson", "de": "Fisch", "it": "Pesce", "tr": "Balık",
        "ar": "سمكة", "he": "דג", "hy": "Ձուկ", "ka": "თევზი",
        "pt": "Peixe", "pl": "Ryba", "cs": "Ryba", "sr": "Риба", "kk": "Балық"
    },
    "Кролик": {
        "en": "Rabbit", "es": "Conejo", "es-MX": "Conejo",
        "fr": "Lapin", "de": "Kaninchen", "it": "Coniglio", "tr": "Tavşan",
        "ar": "أرنب", "he": "ארנב", "hy": "Ճագար", "ka": "კურდღელი",
        "pt": "Coelho", "pl": "Królik", "cs": "Králík", "sr": "Зец", "kk": "Қоян"
    },
    "Морская свинка": {
        "en": "Guinea Pig", "es": "Cobaya", "es-MX": "Cobaya",
        "fr": "Cochon d'Inde", "de": "Meerschweinchen", "it": "Cavia", "tr": "Kobay",
        "ar": "خنزير غينيا", "he": "שרקן", "hy": "Ծովախոզուկ", "ka": "ზღვის გოჭი",
        "pt": "Porquinho-da-índia", "pl": "Świnka morska", "cs": "Morče", "sr": "Заморче", "kk": "Теңіз шошқасы"
    },
    "Черепаха": {
        "en": "Turtle", "es": "Tortuga", "es-MX": "Tortuga",
        "fr": "Tortue", "de": "Schildkröte", "it": "Tartaruga", "tr": "Kaplumbağa",
        "ar": "سلحفاة", "he": "צב", "hy": "Կրիա", "ka": "კუ",
        "pt": "Tartaruga", "pl": "Żółw", "cs": "Želva", "sr": "Корњача", "kk": "Тасбақа"
    },
    
    # ========== ДИКИЕ ЖИВОТНЫЕ ==========
    "Лев": {
        "en": "Lion", "es": "León", "es-MX": "León",
        "fr": "Lion", "de": "Löwe", "it": "Leone", "tr": "Aslan",
        "ar": "أسد", "he": "אריה", "hy": "Առյուծ", "ka": "ლომი",
        "pt": "Leão", "pl": "Lew", "cs": "Lev", "sr": "Лав", "kk": "Арыстан"
    },
    "Тигр": {
        "en": "Tiger", "es": "Tigre", "es-MX": "Tigre",
        "fr": "Tigre", "de": "Tiger", "it": "Tigre", "tr": "Kaplan",
        "ar": "نمر", "he": "נמר", "hy": "Վագր", "ka": "ვეფხვი",
        "pt": "Tigre", "pl": "Tygrys", "cs": "Tygr", "sr": "Тигар", "kk": "Жолбарыс"
    },
    "Медведь": {
        "en": "Bear", "es": "Oso", "es-MX": "Oso",
        "fr": "Ours", "de": "Bär", "it": "Orso", "tr": "Ayı",
        "ar": "دب", "he": "דוב", "hy": "Արջ", "ka": "დათვი",
        "pt": "Urso", "pl": "Niedźwiedź", "cs": "Medvěd", "sr": "Медвед", "kk": "Аю"
    },
    "Волк": {
        "en": "Wolf", "es": "Lobo", "es-MX": "Lobo",
        "fr": "Loup", "de": "Wolf", "it": "Lupo", "tr": "Kurt",
        "ar": "ذئب", "he": "זאב", "hy": "Գայլ", "ka": "მგელი",
        "pt": "Lobo", "pl": "Wilk", "cs": "Vlk", "sr": "Вук", "kk": "Қасқыр"
    },
    "Лиса": {
        "en": "Fox", "es": "Zorro", "es-MX": "Zorro",
        "fr": "Renard", "de": "Fuchs", "it": "Volpe", "tr": "Tilki",
        "ar": "ثعلب", "he": "שועל", "hy": "Աղվես", "ka": "მელა",
        "pt": "Raposa", "pl": "Lis", "cs": "Liška", "sr": "Лисица", "kk": "Түлкі"
    },
    "Заяц": {
        "en": "Hare", "es": "Liebre", "es-MX": "Liebre",
        "fr": "Lièvre", "de": "Hase", "it": "Lepre", "tr": "Tavşan",
        "ar": "أرنب بري", "he": "ארנבת", "hy": "Նապաստակ", "ka": "კურდღელი",
        "pt": "Lebre", "pl": "Zając", "cs": "Zajíc", "sr": "Зец", "kk": "Қоян"
    },
    "Белка": {
        "en": "Squirrel", "es": "Ardilla", "es-MX": "Ardilla",
        "fr": "Écureuil", "de": "Eichhörnchen", "it": "Scoiattolo", "tr": "Sincap",
        "ar": "سنجاب", "he": "סנאי", "hy": "Սկյուռ", "ka": "ციყვი",
        "pt": "Esquilo", "pl": "Wiewiórka", "cs": "Veverka", "sr": "Веверица", "kk": "Тиін"
    },
    "Ёж": {
        "en": "Hedgehog", "es": "Erizo", "es-MX": "Erizo",
        "fr": "Hérisson", "de": "Igel", "it": "Riccio", "tr": "Kirpi",
        "ar": "قنفذ", "he": "קיפוד", "hy": "Ոզնի", "ka": "ზღარბი",
        "pt": "Ouriço", "pl": "Jeż", "cs": "Ježek", "sr": "Јеж", "kk": "Кірпі"
    },
    
    # ========== ЖИВОТНЫЕ ТЁПЛЫХ СТРАН ==========
    "Слон": {
        "en": "Elephant", "es": "Elefante", "es-MX": "Elefante",
        "fr": "Éléphant", "de": "Elefant", "it": "Elefante", "tr": "Fil",
        "ar": "فيل", "he": "פיל", "hy": "Փիղ", "ka": "სპილო",
        "pt": "Elefante", "pl": "Słoń", "cs": "Slon", "sr": "Слон", "kk": "Піл"
    },
    "Жираф": {
        "en": "Giraffe", "es": "Jirafa", "es-MX": "Jirafa",
        "fr": "Girafe", "de": "Giraffe", "it": "Giraffa", "tr": "Zürafa",
        "ar": "زرافة", "he": "ג'ירף", "hy": "Ընձուղտ", "ka": "ჟირაფი",
        "pt": "Girafa", "pl": "Żyrafa", "cs": "Žirafa", "sr": "Жирафа", "kk": "Керік"
    },
    "Зебра": {
        "en": "Zebra", "es": "Cebra", "es-MX": "Cebra",
        "fr": "Zèbre", "de": "Zebra", "it": "Zebra", "tr": "Zebra",
        "ar": "حمار وحشي", "he": "זברה", "hy": "Զեբրա", "ka": "ზებრა",
        "pt": "Zebra", "pl": "Zebra", "cs": "Zebra", "sr": "Зебра", "kk": "Зебра"
    },
    "Обезьяна": {
        "en": "Monkey", "es": "Mono", "es-MX": "Mono",
        "fr": "Singe", "de": "Affe", "it": "Scimmia", "tr": "Maymun",
        "ar": "قرد", "he": "קוף", "hy": "Կապիկ", "ka": "მაიმუნი",
        "pt": "Macaco", "pl": "Małpa", "cs": "Opice", "sr": "Мајмун", "kk": "Маймыл"
    },
    "Крокодил": {
        "en": "Crocodile", "es": "Cocodrilo", "es-MX": "Cocodrilo",
        "fr": "Crocodile", "de": "Krokodil", "it": "Coccodrillo", "tr": "Timsah",
        "ar": "تمساح", "he": "תנין", "hy": "Կրոկոդիլ", "ka": "ნიანგი",
        "pt": "Crocodilo", "pl": "Krokodyl", "cs": "Krokodýl", "sr": "Крокодил", "kk": "Қолтырауын"
    },
    "Бегемот": {
        "en": "Hippopotamus", "es": "Hipopótamo", "es-MX": "Hipopótamo",
        "fr": "Hippopotame", "de": "Nilpferd", "it": "Ippopotamo", "tr": "Su aygırı",
        "ar": "فرس النهر", "he": "היפופוטם", "hy": "Գետաձի", "ka": "ჰიპოპოტამი",
        "pt": "Hipopótamo", "pl": "Hipopotam", "cs": "Hroch", "sr": "Нилски коњ", "kk": "Су жылқысы"
    },
    "Носорог": {
        "en": "Rhinoceros", "es": "Rinoceronte", "es-MX": "Rinoceronte",
        "fr": "Rhinocéros", "de": "Nashorn", "it": "Rinoceronte", "tr": "Gergedan",
        "ar": "وحيد القرن", "he": "קרנף", "hy": "Ռնգեղջյուր", "ka": "მუცელი",
        "pt": "Rinoceronte", "pl": "Nosorożec", "cs": "Nosorožec", "sr": "Носорог", "kk": "Мүйізтұмсық"
    },
    "Кенгуру": {
        "en": "Kangaroo", "es": "Canguro", "es-MX": "Canguro",
        "fr": "Kangourou", "de": "Känguru", "it": "Canguro", "tr": "Kanguru",
        "ar": "كانغارو", "he": "קנגורו", "hy": "Կենգուրու", "ka": "კენგურუ",
        "pt": "Canguru", "pl": "Kangur", "cs": "Klokan", "sr": "Кенгур", "kk": "Кенгуру"
    },
    
    # ========== ВОДНЫЙ МИР ==========
    "Дельфин": {
        "en": "Dolphin", "es": "Delfín", "es-MX": "Delfín",
        "fr": "Dauphin", "de": "Delfin", "it": "Delfino", "tr": "Yunus",
        "ar": "دلفين", "he": "דולפין", "hy": "Դելֆին", "ka": "დელფინი",
        "pt": "Golfinho", "pl": "Delfin", "cs": "Delfín", "sr": "Делфин", "kk": "Дельфин"
    },
    "Кит": {
        "en": "Whale", "es": "Ballena", "es-MX": "Ballena",
        "fr": "Baleine", "de": "Wal", "it": "Balena", "tr": "Balina",
        "ar": "حوت", "he": "לוויתן", "hy": "Կետ", "ka": "ვეშაპი",
        "pt": "Baleia", "pl": "Wieloryb", "cs": "Velryba", "sr": "Кит", "kk": "Кит"
    },
    "Акула": {
        "en": "Shark", "es": "Tiburón", "es-MX": "Tiburón",
        "fr": "Requin", "de": "Hai", "it": "Squalo", "tr": "Köpekbalığı",
        "ar": "قرش", "he": "כריש", "hy": "Շնաձուկ", "ka": "ზვიგენი",
        "pt": "Tubarão", "pl": "Rekin", "cs": "Žralok", "sr": "Ајкула", "kk": "Акула"
    },
    "Медуза": {
        "en": "Jellyfish", "es": "Medusa", "es-MX": "Medusa",
        "fr": "Méduse", "de": "Qualle", "it": "Medusa", "tr": "Denizanası",
        "ar": "قنديل البحر", "he": "מדוזה", "hy": "Մեդուզա", "ka": "მედუზა",
        "pt": "Água-viva", "pl": "Meduza", "cs": "Medúza", "sr": "Медуза", "kk": "Медуза"
    },
    "Морская звезда": {
        "en": "Starfish", "es": "Estrella de mar", "es-MX": "Estrella de mar",
        "fr": "Étoile de mer", "de": "Seestern", "it": "Stella marina", "tr": "Deniz yıldızı",
        "ar": "نجم البحر", "he": "כוכב ים", "hy": "Ծովային աստղ", "ka": "ზღვის ვარსკვლავი",
        "pt": "Estrela-do-mar", "pl": "Rozgwiazda", "cs": "Mořská hvězdice", "sr": "Морска звезда", "kk": "Теңіз жұлдызы"
    },
    "Краб": {
        "en": "Crab", "es": "Cangrejo", "es-MX": "Cangrejo",
        "fr": "Crabe", "de": "Krabbe", "it": "Granchio", "tr": "Yengeç",
        "ar": "سلطعون", "he": "סרטן", "hy": "Խեցգետին", "ka": "კიბორჩხალა",
        "pt": "Caranguejo", "pl": "Krab", "cs": "Krab", "sr": "Рак", "kk": "Шаян"
    },
    "Осьминог": {
        "en": "Octopus", "es": "Pulpo", "es-MX": "Pulpo",
        "fr": "Pieuvre", "de": "Krake", "it": "Polpo", "tr": "Ahtapot",
        "ar": "أخطبوط", "he": "תמנון", "hy": "Ութոտնուկ", "ka": "რვაფეხა",
        "pt": "Polvo", "pl": "Ośmiornica", "cs": "Chobotnice", "sr": "Хоботница", "kk": "Сегіз аяқ"
    },
    "Тюлень": {
        "en": "Seal", "es": "Foca", "es-MX": "Foca",
        "fr": "Phoque", "de": "Robbe", "it": "Foca", "tr": "Fok balığı",
        "ar": "فقمة", "he": "כלב ים", "hy": "Կնճիռ", "ka": "სელაპი",
        "pt": "Foca", "pl": "Foka", "cs": "Tuleň", "sr": "Фока", "kk": "Итбалық"
    },
    
    # ========== ПТИЦЫ ==========
    "Воробей": {
        "en": "Sparrow", "es": "Gorrión", "es-MX": "Gorrión",
        "fr": "Moineau", "de": "Spatz", "it": "Passero", "tr": "Serçe",
        "ar": "عصفور", "he": "דרור", "hy": "Ճնճղուկ", "ka": "ბეღურა",
        "pt": "Pardal", "pl": "Wróbel", "cs": "Vrabec", "sr": "Врабац", "kk": "Торғай"
    },
    "Синица": {
        "en": "Tit", "es": "Herrerillo", "es-MX": "Herrerillo",
        "fr": "Mésange", "de": "Meise", "it": "Cinciallegra", "tr": "Baştankara",
        "ar": "قرقف", "he": "ירגזי", "hy": "Երաշտահավ", "ka": "ჩიტბატონა",
        "pt": "Chapim", "pl": "Sikora", "cs": "Sýkora", "sr": "Сеница", "kk": "Шымшық"
    },
    "Ворона": {
        "en": "Crow", "es": "Cuervo", "es-MX": "Cuervo",
        "fr": "Corbeau", "de": "Krähe", "it": "Corvo", "tr": "Karga",
        "ar": "غراب", "he": "עורב", "hy": "Ագռավ", "ka": "ყორანი",
        "pt": "Corvo", "pl": "Wrona", "cs": "Vrána", "sr": "Врана", "kk": "Қарға"
    },
    "Голубь": {
        "en": "Pigeon", "es": "Paloma", "es-MX": "Paloma",
        "fr": "Pigeon", "de": "Taube", "it": "Piccione", "tr": "Güvercin",
        "ar": "حمامة", "he": "יונה", "hy": "Աղավնի", "ka": "მტრედი",
        "pt": "Pombo", "pl": "Gołąb", "cs": "Holub", "sr": "Голуб", "kk": "Көгершін"
    },
    "Дятел": {
        "en": "Woodpecker", "es": "Pájaro carpintero", "es-MX": "Pájaro carpintero",
        "fr": "Pic", "de": "Specht", "it": "Picchio", "tr": "Ağaçkakan",
        "ar": "نقار الخشب", "he": "נקר", "hy": "Փայտփորիկ", "ka": "კოდალა",
        "pt": "Pica-pau", "pl": "Dzięcioł", "cs": "Datel", "sr": "Дете", "kk": "Тоқылдақ"
    },
    "Сова": {
        "en": "Owl", "es": "Búho", "es-MX": "Búho",
        "fr": "Hibou", "de": "Eule", "it": "Gufo", "tr": "Baykuş",
        "ar": "بومة", "he": "ינשוף", "hy": "Բու", "ka": "ბუ",
        "pt": "Coruja", "pl": "Sowa", "cs": "Sova", "sr": "Сова", "kk": "Үкі"
    },
    "Орел": {
        "en": "Eagle", "es": "Águila", "es-MX": "Águila",
        "fr": "Aigle", "de": "Adler", "it": "Aquila", "tr": "Kartal",
        "ar": "نسر", "he": "נשר", "hy": "Արծիվ", "ka": "არწივი",
        "pt": "Águia", "pl": "Orzeł", "cs": "Orel", "sr": "Орао", "kk": "Бүркіт"
    },
    "Пеликан": {
        "en": "Pelican", "es": "Pelícano", "es-MX": "Pelícano",
        "fr": "Pélican", "de": "Pelikan", "it": "Pellicano", "tr": "Pelikan",
        "ar": "البجع", "he": "שקנאי", "hy": "Ջրաղավնի", "ka": "ვარდისფერი",
        "pt": "Pelicano", "pl": "Pelikan", "cs": "Pelikán", "sr": "Пеликан", "kk": "Пеликан"
    },
    
    # ========== НАСЕКОМЫЕ ==========
    "Бабочка": {
        "en": "Butterfly", "es": "Mariposa", "es-MX": "Mariposa",
        "fr": "Papillon", "de": "Schmetterling", "it": "Farfalla", "tr": "Kelebek",
        "ar": "فراشة", "he": "פרפר", "hy": "Թիթեռ", "ka": "პეპელა",
        "pt": "Borboleta", "pl": "Motyl", "cs": "Motýl", "sr": "Лептир", "kk": "Көбелек"
    },
    "Пчела": {
        "en": "Bee", "es": "Abeja", "es-MX": "Abeja",
        "fr": "Abeille", "de": "Biene", "it": "Ape", "tr": "Arı",
        "ar": "نحلة", "he": "דבורה", "hy": "Մեղու", "ka": "ფუტკარი",
        "pt": "Abelha", "pl": "Pszczoła", "cs": "Včela", "sr": "Пчела", "kk": "Ара"
    },
    "Муравей": {
        "en": "Ant", "es": "Hormiga", "es-MX": "Hormiga",
        "fr": "Fourmi", "de": "Ameise", "it": "Formica", "tr": "Karınca",
        "ar": "نملة", "he": "נמלה", "hy": "Մրջյուն", "ka": "ჭიანჭველა",
        "pt": "Formiga", "pl": "Mrówka", "cs": "Mravenec", "sr": "Мрав", "kk": "Құмырсқа"
    },
    "Жук": {
        "en": "Beetle", "es": "Escarabajo", "es-MX": "Escarabajo",
        "fr": "Scarabée", "de": "Käfer", "it": "Scarabeo", "tr": "Böcek",
        "ar": "خنفساء", "he": "חיפושית", "hy": "Զատիկ", "ka": "ხოჭო",
        "pt": "Besouro", "pl": "Żuk", "cs": "Brouk", "sr": "Буба", "kk": "Қоңыз"
    },
    "Божья коровка": {
        "en": "Ladybug", "es": "Mariquita", "es-MX": "Catarina",
        "fr": "Coccinelle", "de": "Marienkäfer", "it": "Coccinella", "tr": "Uğurböceği",
        "ar": "دعسوقة", "he": "פרת משה רבנו", "hy": "Նավակ", "ka": "ჭიაყელა",
        "pt": "Joaninha", "pl": "Biedronka", "cs": "Beruška", "sr": "Бубамара", "kk": "Қандала қоңыз"
    },
    "Кузнечик": {
        "en": "Grasshopper", "es": "Saltamontes", "es-MX": "Saltamontes",
        "fr": "Sauterelle", "de": "Heuschrecke", "it": "Cavalletta", "tr": "Çekirge",
        "ar": "جندب", "he": "חגב", "hy": "Մարախ", "ka": "კალიაკი",
        "pt": "Gafanhoto", "pl": "Konik polny", "cs": "Kobylka", "sr": "Скакавац", "kk": "Шегіртке"
    },
    "Стрекоза": {
        "en": "Dragonfly", "es": "Libélula", "es-MX": "Libélula",
        "fr": "Libellule", "de": "Libelle", "it": "Libellula", "tr": "Yusufçuk",
        "ar": "يعسوب", "he": "שפירית", "hy": "Ճպուռ", "ka": "ლოკოკო",
        "pt": "Libélula", "pl": "Ważka", "cs": "Vážka", "sr": "Вилински коњиц", "kk": "Інелік"
    },
    "Муха": {
        "en": "Fly", "es": "Mosca", "es-MX": "Mosca",
        "fr": "Mouche", "de": "Fliege", "it": "Mosca", "tr": "Sinek",
        "ar": "ذبابة", "he": "זבוב", "hy": "Ճանճ", "ka": "ბუზი",
        "pt": "Mosca", "pl": "Mucha", "cs": "Moucha", "sr": "Мува", "kk": "Шыбын"
    },
    
    # ========== ЦВЕТА ==========
    "Красный": {
        "en": "Red", "es": "Rojo", "es-MX": "Rojo",
        "fr": "Rouge", "de": "Rot", "it": "Rosso", "tr": "Kırmızı",
        "ar": "أحمر", "he": "אדום", "hy": "Կարմիր", "ka": "წითელი",
        "pt": "Vermelho", "pl": "Czerwony", "cs": "Červený", "sr": "Црвен", "kk": "Қызыл"
    },
    "Оранжевый": {
        "en": "Orange", "es": "Naranja", "es-MX": "Naranja",
        "fr": "Orange", "de": "Orange", "it": "Arancione", "tr": "Turuncu",
        "ar": "برتقالي", "he": "כתום", "hy": "Նարնջագույն", "ka": "ნარინჯისფერი",
        "pt": "Laranja", "pl": "Pomarańczowy", "cs": "Oranžový", "sr": "Наранџаст", "kk": "Сарғылт"
    },
    "Желтый": {
        "en": "Yellow", "es": "Amarillo", "es-MX": "Amarillo",
        "fr": "Jaune", "de": "Gelb", "it": "Giallo", "tr": "Sarı",
        "ar": "أصفر", "he": "צהוב", "hy": "Դեղին", "ka": "ყვითელი",
        "pt": "Amarelo", "pl": "Żółty", "cs": "Žlutý", "sr": "Жут", "kk": "Сары"
    },
    "Зеленый": {
        "en": "Green", "es": "Verde", "es-MX": "Verde",
        "fr": "Vert", "de": "Grün", "it": "Verde", "tr": "Yeşil",
        "ar": "أخضر", "he": "ירוק", "hy": "Կանաչ", "ka": "მწვანე",
        "pt": "Verde", "pl": "Zielony", "cs": "Zelený", "sr": "Зелен", "kk": "Жасыл"
    },
    "Голубой": {
        "en": "Light Blue", "es": "Celeste", "es-MX": "Celeste",
        "fr": "Bleu clair", "de": "Hellblau", "it": "Azzurro", "tr": "Açık Mavi",
        "ar": "أزرق فاتح", "he": "תכלת", "hy": "Երկնագույն", "ka": "ღია ლურჯი",
        "pt": "Azul claro", "pl": "Jasnoniebieski", "cs": "Světle modrý", "sr": "Светлоплав", "kk": "Көк"
    },
    "Синий": {
        "en": "Blue", "es": "Azul", "es-MX": "Azul",
        "fr": "Bleu", "de": "Blau", "it": "Blu", "tr": "Mavi",
        "ar": "أزرق", "he": "כחול", "hy": "Կապույտ", "ka": "ლურჯი",
        "pt": "Azul", "pl": "Niebieski", "cs": "Modrý", "sr": "Плав", "kk": "Көгілдір"
    },
    "Фиолетовый": {
        "en": "Purple", "es": "Violeta", "es-MX": "Morado",
        "fr": "Violet", "de": "Lila", "it": "Viola", "tr": "Mor",
        "ar": "بنفسجي", "he": "סגול", "hy": "Մանուշակագույն", "ka": "იისფერი",
        "pt": "Roxo", "pl": "Fioletowy", "cs": "Fialový", "sr": "Љубичаст", "kk": "Күлгін"
    },
    "Розовый": {
        "en": "Pink", "es": "Rosa", "es-MX": "Rosa",
        "fr": "Rose", "de": "Rosa", "it": "Rosa", "tr": "Pembe",
        "ar": "وردي", "he": "ורוד", "hy": "Վարդագույն", "ka": "ვარდისფერი",
        "pt": "Rosa", "pl": "Różowy", "cs": "Růžový", "sr": "Розе", "kk": "Қызғылт"
    },
    "Коричневый": {
        "en": "Brown", "es": "Marrón", "es-MX": "Café",
        "fr": "Marron", "de": "Braun", "it": "Marrone", "tr": "Kahverengi",
        "ar": "بني", "he": "חום", "hy": "Շագանակագույն", "ka": "ყავისფერი",
        "pt": "Marrom", "pl": "Brązowy", "cs": "Hnědý", "sr": "Смеђ", "kk": "Қоңыр"
    },
    "Черный": {
        "en": "Black", "es": "Negro", "es-MX": "Negro",
        "fr": "Noir", "de": "Schwarz", "it": "Nero", "tr": "Siyah",
        "ar": "أسود", "he": "שחור", "hy": "Սև", "ka": "შავი",
        "pt": "Preto", "pl": "Czarny", "cs": "Černý", "sr": "Црн", "kk": "Қара"
    },
    "Белый": {
        "en": "White", "es": "Blanco", "es-MX": "Blanco",
        "fr": "Blanc", "de": "Weiß", "it": "Bianco", "tr": "Beyaz",
        "ar": "أبيض", "he": "לבן", "hy": "Սպիտակ", "ka": "თეთრი",
        "pt": "Branco", "pl": "Biały", "cs": "Bílý", "sr": "Бео", "kk": "Ақ"
    },
    "Серый": {
        "en": "Gray", "es": "Gris", "es-MX": "Gris",
        "fr": "Gris", "de": "Grau", "it": "Grigio", "tr": "Gri",
        "ar": "رمادي", "he": "אפור", "hy": "Մոխրագույն", "ka": "რუხი",
        "pt": "Cinza", "pl": "Szary", "cs": "Šedý", "sr": "Сив", "kk": "Сұр"
    },
}

def get_translation(russian_word):
    """Получить переводы слова на все языки"""
    if russian_word in TRANSLATIONS:
        trans = {"ru": russian_word}
        trans.update(TRANSLATIONS[russian_word])
        return trans
    else:
        # Если перевода нет, используем русское слово
        print(f"⚠️  Нет перевода для '{russian_word}', используем русский")
        return {
            "ru": russian_word,
            "en": russian_word,
            "es": russian_word,
            "es-MX": russian_word,
            "fr": russian_word,
            "de": russian_word,
            "it": russian_word,
            "tr": russian_word,
            "ar": russian_word,
            "he": russian_word,
            "hy": russian_word,
            "ka": russian_word,
            "pt": russian_word,
            "pl": russian_word,
            "cs": russian_word,
            "sr": russian_word,
            "kk": russian_word
        }

