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
    
    # ========== ПОДКАТЕГОРИИ ЕДЫ ==========
    "Фрукты": {
        "en": "Fruits", "es": "Frutas", "es-MX": "Frutas",
        "fr": "Fruits", "de": "Früchte", "it": "Frutta", "tr": "Meyveler",
        "ar": "فواكه", "he": "פירות", "hy": "Մրգեր", "ka": "ხილი",
        "pt": "Frutas", "pl": "Owoce", "cs": "Ovoce", "sr": "Воће", "kk": "Жемістер"
    },
    "Овощи": {
        "en": "Vegetables", "es": "Verduras", "es-MX": "Verduras",
        "fr": "Légumes", "de": "Gemüse", "it": "Verdure", "tr": "Sebzeler",
        "ar": "خضروات", "he": "ירקות", "hy": "Բանջարեղեն", "ka": "ბოსტნეული",
        "pt": "Vegetais", "pl": "Warzywa", "cs": "Zelenina", "sr": "Поврће", "kk": "Көкөністер"
    },
    "Ягоды": {
        "en": "Berries", "es": "Bayas", "es-MX": "Bayas",
        "fr": "Baies", "de": "Beeren", "it": "Bacche", "tr": "Meyveler",
        "ar": "توت", "he": "פירות יער", "hy": "Հատապտուղներ", "ka": "კენკრა",
        "pt": "Bagas", "pl": "Jagody", "cs": "Bobule", "sr": "Бобице", "kk": "Жемістер"
    },
    "Молочные продукты": {
        "en": "Dairy Products", "es": "Productos Lácteos", "es-MX": "Productos Lácteos",
        "fr": "Produits Laitiers", "de": "Milchprodukte", "it": "Prodotti Lattiero-caseari", "tr": "Süt Ürünleri",
        "ar": "منتجات الألبان", "he": "מוצרי חלב", "hy": "Կաթնամթերք", "ka": "რძის პროდუქტები",
        "pt": "Laticínios", "pl": "Nabiał", "cs": "Mléčné výrobky", "sr": "Млечни производи", "kk": "Сүт өнімдері"
    },
    "Мясо и рыба": {
        "en": "Meat and Fish", "es": "Carne y Pescado", "es-MX": "Carne y Pescado",
        "fr": "Viande et Poisson", "de": "Fleisch und Fisch", "it": "Carne e Pesce", "tr": "Et ve Balık",
        "ar": "لحوم وأسماك", "he": "בשר ודגים", "hy": "Միս և ձուկ", "ka": "ხორცი და თევზი",
        "pt": "Carne e Peixe", "pl": "Mięso i Ryby", "cs": "Maso a Ryby", "sr": "Месо и риба", "kk": "Ет пен балық"
    },
    "Сладости": {
        "en": "Sweets", "es": "Dulces", "es-MX": "Dulces",
        "fr": "Sucreries", "de": "Süßigkeiten", "it": "Dolci", "tr": "Tatlılar",
        "ar": "حلويات", "he": "ממתקים", "hy": "Քաղցրեղեն", "ka": "ტკბილეული",
        "pt": "Doces", "pl": "Słodycze", "cs": "Sladkosti", "sr": "Слаткиши", "kk": "Тәттілер"
    },
    "Напитки": {
        "en": "Drinks", "es": "Bebidas", "es-MX": "Bebidas",
        "fr": "Boissons", "de": "Getränke", "it": "Bevande", "tr": "İçecekler",
        "ar": "مشروبات", "he": "משקאות", "hy": "Խմիչքներ", "ka": "სასმელები",
        "pt": "Bebidas", "pl": "Napoje", "cs": "Nápoje", "sr": "Напитак", "kk": "Сусындар"
    },
    "Хлеб и выпечка": {
        "en": "Bread and Bakery", "es": "Pan y Repostería", "es-MX": "Pan y Repostería",
        "fr": "Pain et Pâtisserie", "de": "Brot und Backwaren", "it": "Pane e Pasticceria", "tr": "Ekmek ve Fırın",
        "ar": "خبز ومعجنات", "he": "לחם ומאפים", "hy": "Հաց և հրուշակեղեն", "ka": "პური და საკონდიტრო",
        "pt": "Pão e Padaria", "pl": "Chleb i Pieczywo", "cs": "Chléb a Pečivo", "sr": "Хлеб и пециво", "kk": "Нан және нан"
    },
    
    # ========== ЕДА: ФРУКТЫ ==========
    "Яблоко": {
        "en": "Apple", "es": "Manzana", "es-MX": "Manzana",
        "fr": "Pomme", "de": "Apfel", "it": "Mela", "tr": "Elma",
        "ar": "تفاحة", "he": "תפוח", "hy": "Խնձոր", "ka": "ვაშლი",
        "pt": "Maçã", "pl": "Jabłko", "cs": "Jablko", "sr": "Јабука", "kk": "Алма"
    },
    "Банан": {
        "en": "Banana", "es": "Plátano", "es-MX": "Plátano",
        "fr": "Banane", "de": "Banane", "it": "Banana", "tr": "Muz",
        "ar": "موزة", "he": "בננה", "hy": "Բանան", "ka": "ბანანი",
        "pt": "Banana", "pl": "Banan", "cs": "Banán", "sr": "Банана", "kk": "Банан"
    },
    "Апельсин": {
        "en": "Orange", "es": "Naranja", "es-MX": "Naranja",
        "fr": "Orange", "de": "Orange", "it": "Arancia", "tr": "Portakal",
        "ar": "برتقال", "he": "תפוז", "hy": "Նարինջ", "ka": "ფორთოხალი",
        "pt": "Laranja", "pl": "Pomarańcza", "cs": "Pomeranč", "sr": "Наранџа", "kk": "Апельсин"
    },
    "Груша": {
        "en": "Pear", "es": "Pera", "es-MX": "Pera",
        "fr": "Poirе", "de": "Birne", "it": "Pera", "tr": "Armut",
        "ar": "كمثرى", "he": "אגס", "hy": "Տանձ", "ka": "მსხალი",
        "pt": "Pêra", "pl": "Gruszka", "cs": "Hruška", "sr": "Крушка", "kk": "Алмұрт"
    },
    "Виноград": {
        "en": "Grape", "es": "Uva", "es-MX": "Uva",
        "fr": "Raisin", "de": "Traube", "it": "Uva", "tr": "Üzüm",
        "ar": "عنب", "he": "ענבים", "hy": "Խաղող", "ka": "ყურძენი",
        "pt": "Uva", "pl": "Winogrono", "cs": "Hrozno", "sr": "Грожђе", "kk": "Жүзім"
    },
    "Клубника": {
        "en": "Strawberry", "es": "Fresa", "es-MX": "Fresa",
        "fr": "Fraise", "de": "Erdbeere", "it": "Fragola", "tr": "Çilek",
        "ar": "فراولة", "he": "תות", "hy": "Մորի", "ka": "მარწყვი",
        "pt": "Morango", "pl": "Truskawka", "cs": "Jahoda", "sr": "Јагода", "kk": "Құлпынай"
    },
    "Арбуз": {
        "en": "Watermelon", "es": "Sandía", "es-MX": "Sandía",
        "fr": "Pastèque", "de": "Wassermelone", "it": "Anguria", "tr": "Karpuz",
        "ar": "بطيخ", "he": "אבטיח", "hy": "Ձմերուկ", "ka": "საზამთრო",
        "pt": "Melancia", "pl": "Arbuz", "cs": "Meloun", "sr": "Лубеница", "kk": "Қарбыз"
    },
    "Персик": {
        "en": "Peach", "es": "Melocotón", "es-MX": "Durazno",
        "fr": "Pêche", "de": "Pfirsich", "it": "Pesca", "tr": "Şeftali",
        "ar": "خوخ", "he": "אפרסק", "hy": "Դեղձ", "ka": "ატამი",
        "pt": "Pêssego", "pl": "Brzoskwinia", "cs": "Broskev", "sr": "Бресква", "kk": "Шабдалы"
    },
    
    # ========== ЕДА: ОВОЩИ ==========
    "Морковь": {
        "en": "Carrot", "es": "Zanahoria", "es-MX": "Zanahoria",
        "fr": "Carotte", "de": "Karotte", "it": "Carota", "tr": "Havuç",
        "ar": "جزر", "he": "גזר", "hy": "Ստեպղեղ", "ka": "სტაფილო",
        "pt": "Cenoura", "pl": "Marchew", "cs": "Mrkev", "sr": "Шаргарепа", "kk": "Сәбіз"
    },
    "Огурец": {
        "en": "Cucumber", "es": "Pepino", "es-MX": "Pepino",
        "fr": "Concombre", "de": "Gurke", "it": "Cetriolo", "tr": "Salatalık",
        "ar": "خيار", "he": "מלפפון", "hy": "Վարունգ", "ka": "კიტრი",
        "pt": "Pepino", "pl": "Ogórek", "cs": "Okurka", "sr": "Краставац", "kk": "Қияр"
    },
    "Помидор": {
        "en": "Tomato", "es": "Tomate", "es-MX": "Jitomate",
        "fr": "Tomate", "de": "Tomate", "it": "Pomodoro", "tr": "Domates",
        "ar": "طماطم", "he": "עגבניה", "hy": "Պոմիդոր", "ka": "პომიდორი",
        "pt": "Tomate", "pl": "Pomidor", "cs": "Rajče", "sr": "Парадајз", "kk": "Қызанақ"
    },
    "Капуста": {
        "en": "Cabbage", "es": "Repollo", "es-MX": "Col",
        "fr": "Chou", "de": "Kohl", "it": "Cavolo", "tr": "Lahana",
        "ar": "ملفوف", "he": "כרוב", "hy": "Կաղամբ", "ka": "კომბოსტო",
        "pt": "Repolho", "pl": "Kapusta", "cs": "Zelí", "sr": "Купус", "kk": "Қырыққабат"
    },
    "Картофель": {
        "en": "Potato", "es": "Patata", "es-MX": "Papa",
        "fr": "Pomme de terre", "de": "Kartoffel", "it": "Patata", "tr": "Patates",
        "ar": "بطاطس", "he": "תפוח אדמה", "hy": "Կարտոֆիլ", "ka": "კარტოფილი",
        "pt": "Batata", "pl": "Ziemniak", "cs": "Brambor", "sr": "Кромпир", "kk": "Картоп"
    },
    "Свекла": {
        "en": "Beet", "es": "Remolacha", "es-MX": "Betabel",
        "fr": "Betterave", "de": "Rübe", "it": "Barbabietola", "tr": "Pancar",
        "ar": "شمندر", "he": "סלק", "hy": "Բազուկ", "ka": "ჭარხალი",
        "pt": "Beterraba", "pl": "Burak", "cs": "Řepa", "sr": "Цвекла", "kk": "Қызылша"
    },
    "Лук": {
        "en": "Onion", "es": "Cebolla", "es-MX": "Cebolla",
        "fr": "Oignon", "de": "Zwiebel", "it": "Cipolla", "tr": "Soğan",
        "ar": "بصل", "he": "בצל", "hy": "Սոխ", "ka": "ხახვი",
        "pt": "Cebola", "pl": "Cebula", "cs": "Cibule", "sr": "Лук", "kk": "Пияз"
    },
    "Перец": {
        "en": "Pepper", "es": "Pimiento", "es-MX": "Chile",
        "fr": "Poivron", "de": "Pfeffer", "it": "Peperone", "tr": "Biber",
        "ar": "فلفل", "he": "פלפל", "hy": "Պղպեղ", "ka": "წიწაკა",
        "pt": "Pimentão", "pl": "Papryka", "cs": "Paprika", "sr": "Паприка", "kk": "Бұрыш"
    },
    
    # ========== ЕДА: ЯГОДЫ ==========
    "Малина": {
        "en": "Raspberry", "es": "Frambuesa", "es-MX": "Frambuesa",
        "fr": "Framboise", "de": "Himbeere", "it": "Lampone", "tr": "Ahududu",
        "ar": "توت العليق", "he": "פטל", "hy": "Ազնվամորի", "ka": "ჟოლო",
        "pt": "Framboesa", "pl": "Malina", "cs": "Malina", "sr": "Малина", "kk": "Таңқурай"
    },
    "Черника": {
        "en": "Blueberry", "es": "Arándano", "es-MX": "Arándano",
        "fr": "Myrtille", "de": "Heidelbeere", "it": "Mirtillo", "tr": "Yaban mersini",
        "ar": "عنب الثعلب", "he": "אוכמניה", "hy": "Կապույտ հատապտուղ", "ka": "მოცვი",
        "pt": "Mirtilo", "pl": "Borówka", "cs": "Brusinka", "sr": "Боровница", "kk": "Жарқырауық"
    },
    "Смородина": {
        "en": "Currant", "es": "Grosella", "es-MX": "Grosella",
        "fr": "Groseille", "de": "Johannisbeere", "it": "Ribes", "tr": "Frenk üzümü",
        "ar": "كشمش", "he": "דומדמנית", "hy": "Սև հատապտուղ", "ka": "მოცვი",
        "pt": "Groselha", "pl": "Porzeczka", "cs": "Rybíz", "sr": "Рибизла", "kk": "Қарақат"
    },
    "Вишня": {
        "en": "Cherry", "es": "Cereza", "es-MX": "Cereza",
        "fr": "Cerise", "de": "Kirsche", "it": "Ciliegia", "tr": "Kiraz",
        "ar": "كرز", "he": "דובדבן", "hy": "Բալ", "ka": "ალუბალი",
        "pt": "Cereja", "pl": "Wiśnia", "cs": "Třešeň", "sr": "Трешња", "kk": "Шие"
    },
    "Ежевика": {
        "en": "Blackberry", "es": "Mora", "es-MX": "Zarzamora",
        "fr": "Mûre", "de": "Brombeere", "it": "Mora", "tr": "Böğürtlen",
        "ar": "توت أسود", "he": "פטל שחור", "hy": "Թզենի", "ka": "მოყვანილი",
        "pt": "Amora", "pl": "Jeżyna", "cs": "Ostružina", "sr": "Купіна", "kk": "Қара жеміс"
    },
    "Крыжовник": {
        "en": "Gooseberry", "es": "Grosella espinosa", "es-MX": "Grosella espinosa",
        "fr": "Groseille à maquereau", "de": "Stachelbeere", "it": "Uva spina", "tr": "Bektaşi üzümü",
        "ar": "كشمش عنب الثعلب", "he": "דומדמנית", "hy": "Դեղձ", "ka": "მოყვანილი",
        "pt": "Groselha", "pl": "Agrest", "cs": "Angrešt", "sr": "Огрозд", "kk": "Қарақат"
    },
    
    # ========== ЕДА: МОЛОЧНЫЕ ПРОДУКТЫ ==========
    "Молоко": {
        "en": "Milk", "es": "Leche", "es-MX": "Leche",
        "fr": "Lait", "de": "Milch", "it": "Latte", "tr": "Süt",
        "ar": "حليب", "he": "חלב", "hy": "Կաթ", "ka": "რძე",
        "pt": "Leite", "pl": "Mleko", "cs": "Mléko", "sr": "Млеко", "kk": "Сүт"
    },
    "Сыр": {
        "en": "Cheese", "es": "Queso", "es-MX": "Queso",
        "fr": "Fromage", "de": "Käse", "it": "Formaggio", "tr": "Peynir",
        "ar": "جبن", "he": "גבינה", "hy": "Պանիր", "ka": "ყველი",
        "pt": "Queijo", "pl": "Ser", "cs": "Sýr", "sr": "Сир", "kk": "Ірімшік"
    },
    "Йогурт": {
        "en": "Yogurt", "es": "Yogur", "es-MX": "Yogur",
        "fr": "Yaourt", "de": "Joghurt", "it": "Yogurt", "tr": "Yoğurt",
        "ar": "زبادي", "he": "יוגורט", "hy": "Յոգուրտ", "ka": "იოგურტი",
        "pt": "Iogurte", "pl": "Jogurt", "cs": "Jogurt", "sr": "Јогурт", "kk": "Йогурт"
    },
    "Масло": {
        "en": "Butter", "es": "Mantequilla", "es-MX": "Mantequilla",
        "fr": "Beurre", "de": "Butter", "it": "Burro", "tr": "Tereyağı",
        "ar": "زبدة", "he": "חמאה", "hy": "Կարագ", "ka": "კარაქი",
        "pt": "Manteiga", "pl": "Masło", "cs": "Máslo", "sr": "Путер", "kk": "Сармай"
    },
    "Сметана": {
        "en": "Sour Cream", "es": "Crema agria", "es-MX": "Crema agria",
        "fr": "Crème aigre", "de": "Sauerrahm", "it": "Panna acida", "tr": "Ekşi krema",
        "ar": "كريمة حامضة", "he": "חמוצה", "hy": "Թթվասեր", "ka": "ჟენი",
        "pt": "Creme azedo", "pl": "Śmietana", "cs": "Zakysaná smetana", "sr": "Павлака", "kk": "Қаймақ"
    },
    "Творог": {
        "en": "Cottage Cheese", "es": "Requesón", "es-MX": "Requesón",
        "fr": "Fromage blanc", "de": "Hüttenkäse", "it": "Ricotta", "tr": "Lor peyniri",
        "ar": "جبن قريش", "he": "גבינת קוטג'", "hy": "Կաթնաշոր", "ka": "ბროხი",
        "pt": "Queijo cottage", "pl": "Twaróg", "cs": "Tvaroh", "sr": "Сир", "kk": "Ірімшік"
    },
    
    # ========== ЕДА: МЯСО И РЫБА ==========
    "Курица": {
        "en": "Chicken", "es": "Pollo", "es-MX": "Pollo",
        "fr": "Poulet", "de": "Huhn", "it": "Pollo", "tr": "Tavuk",
        "ar": "دجاج", "he": "תרנגולת", "hy": "Հավ", "ka": "ქათამი",
        "pt": "Frango", "pl": "Kurczak", "cs": "Kuře", "sr": "Пиле", "kk": "Тауық"
    },
    "Говядина": {
        "en": "Beef", "es": "Carne de res", "es-MX": "Carne de res",
        "fr": "Bœuf", "de": "Rindfleisch", "it": "Manzo", "tr": "Sığır eti",
        "ar": "لحم بقري", "he": "בשר בקר", "hy": "Տավարի միս", "ka": "ტრაპეზი",
        "pt": "Carne bovina", "pl": "Wołowina", "cs": "Hovězí", "sr": "Говедина", "kk": "Сиыр еті"
    },
    "Рыба": {
        "en": "Fish", "es": "Pescado", "es-MX": "Pescado",
        "fr": "Poisson", "de": "Fisch", "it": "Pesce", "tr": "Balık",
        "ar": "سمك", "he": "דג", "hy": "Ձուկ", "ka": "თევზი",
        "pt": "Peixe", "pl": "Ryba", "cs": "Ryba", "sr": "Риба", "kk": "Балық"
    },
    "Колбаса": {
        "en": "Sausage", "es": "Salchicha", "es-MX": "Salchicha",
        "fr": "Saucisse", "de": "Wurst", "it": "Salsiccia", "tr": "Sosis",
        "ar": "نقانق", "he": "נקניק", "hy": "Միս", "ka": "ძიძი",
        "pt": "Salsicha", "pl": "Kiełbasa", "cs": "Klobása", "sr": "Кобасица", "kk": "Шұжық"
    },
    
    # ========== ЕДА: СЛАДОСТИ ==========
    "Шоколад": {
        "en": "Chocolate", "es": "Chocolate", "es-MX": "Chocolate",
        "fr": "Chocolat", "de": "Schokolade", "it": "Cioccolato", "tr": "Çikolata",
        "ar": "شوكولاتة", "he": "שוקולד", "hy": "Շոկոլադ", "ka": "შოკოლადი",
        "pt": "Chocolate", "pl": "Czekolada", "cs": "Čokoláda", "sr": "Чоколада", "kk": "Шоколад"
    },
    "Конфеты": {
        "en": "Candy", "es": "Caramelo", "es-MX": "Dulce",
        "fr": "Bonbon", "de": "Bonbon", "it": "Caramella", "tr": "Şeker",
        "ar": "حلوى", "he": "סוכריה", "hy": "Քաղցրավենիք", "ka": "კანფეტი",
        "pt": "Doce", "pl": "Cukierek", "cs": "Bonbón", "sr": "Бомбон", "kk": "Кәмпит"
    },
    "Торт": {
        "en": "Cake", "es": "Pastel", "es-MX": "Pastel",
        "fr": "Gâteau", "de": "Kuchen", "it": "Torta", "tr": "Pasta",
        "ar": "كعكة", "he": "עוגה", "hy": "Տորթ", "ka": "ტორტი",
        "pt": "Bolo", "pl": "Ciasto", "cs": "Koláč", "sr": "Торта", "kk": "Торт"
    },
    "Мороженое": {
        "en": "Ice Cream", "es": "Helado", "es-MX": "Helado",
        "fr": "Glace", "de": "Eis", "it": "Gelato", "tr": "Dondurma",
        "ar": "آيس كريم", "he": "גלידה", "hy": "Պաղպաղակ", "ka": "ყინული",
        "pt": "Sorvete", "pl": "Lody", "cs": "Zmrzlina", "sr": "Сладолед", "kk": "Балмұздақ"
    },
    "Печенье": {
        "en": "Cookie", "es": "Galleta", "es-MX": "Galleta",
        "fr": "Biscuit", "de": "Keks", "it": "Biscotto", "tr": "Kurabiye",
        "ar": "بسكويت", "he": "עוגייה", "hy": "Պեչենի", "ka": "ფუნთუშა",
        "pt": "Biscoito", "pl": "Ciastko", "cs": "Sušenka", "sr": "Колач", "kk": "Печенье"
    },
    "Пирожное": {
        "en": "Pastry", "es": "Pastel", "es-MX": "Pastelito",
        "fr": "Pâtisserie", "de": "Gebäck", "it": "Pasticcino", "tr": "Pasta",
        "ar": "معجنات", "he": "מאפה", "hy": "Հրուշակեղեն", "ka": "ნამცხვარი",
        "pt": "Doce", "pl": "Ciastko", "cs": "Zákusek", "sr": "Колач", "kk": "Тортты"
    },
    
    # ========== ЕДА: НАПИТКИ ==========
    "Вода": {
        "en": "Water", "es": "Agua", "es-MX": "Agua",
        "fr": "Eau", "de": "Wasser", "it": "Acqua", "tr": "Su",
        "ar": "ماء", "he": "מים", "hy": "Ջուր", "ka": "წყალი",
        "pt": "Água", "pl": "Woda", "cs": "Voda", "sr": "Вода", "kk": "Су"
    },
    "Сок": {
        "en": "Juice", "es": "Zumo", "es-MX": "Jugo",
        "fr": "Jus", "de": "Saft", "it": "Succo", "tr": "Meyve suyu",
        "ar": "عصير", "he": "מיץ", "hy": "Հյութ", "ka": "წვენი",
        "pt": "Suco", "pl": "Sok", "cs": "Džus", "sr": "Сок", "kk": "Шырын"
    },
    "Чай": {
        "en": "Tea", "es": "Té", "es-MX": "Té",
        "fr": "Thé", "de": "Tee", "it": "Tè", "tr": "Çay",
        "ar": "شاي", "he": "תה", "hy": "Տեյ", "ka": "ჩაი",
        "pt": "Chá", "pl": "Herbata", "cs": "Čaj", "sr": "Чај", "kk": "Шай"
    },
    "Кофе": {
        "en": "Coffee", "es": "Café", "es-MX": "Café",
        "fr": "Café", "de": "Kaffee", "it": "Caffè", "tr": "Kahve",
        "ar": "قهوة", "he": "קפה", "hy": "Սրճարան", "ka": "ყავა",
        "pt": "Café", "pl": "Kawa", "cs": "Káva", "sr": "Кафа", "kk": "Кофе"
    },
    "Лимонад": {
        "en": "Lemonade", "es": "Limonada", "es-MX": "Limonada",
        "fr": "Limonade", "de": "Limonade", "it": "Limonata", "tr": "Limonata",
        "ar": "عصير الليمون", "he": "לימונדה", "hy": "Լիմոնադ", "ka": "ლიმონათი",
        "pt": "Limonada", "pl": "Limonada", "cs": "Limonáda", "sr": "Лимонада", "kk": "Лимон"
    },
    
    # ========== ЕДА: ХЛЕБ И ВЫПЕЧКА ==========
    "Хлеб": {
        "en": "Bread", "es": "Pan", "es-MX": "Pan",
        "fr": "Pain", "de": "Brot", "it": "Pane", "tr": "Ekmek",
        "ar": "خبز", "he": "לחם", "hy": "Հաց", "ka": "პური",
        "pt": "Pão", "pl": "Chleb", "cs": "Chléb", "sr": "Хлеб", "kk": "Нан"
    },
    "Булка": {
        "en": "Bun", "es": "Bollo", "es-MX": "Panecillo",
        "fr": "Petit pain", "de": "Brötchen", "it": "Panino", "tr": "Çörek",
        "ar": "كعكة صغيرة", "he": "לחמניה", "hy": "Փոքր հաց", "ka": "ბულკი",
        "pt": "Pãozinho", "pl": "Bułka", "cs": "Houska", "sr": "Плескавица", "kk": "Булочка"
    },
    "Батон": {
        "en": "Loaf", "es": "Barra de pan", "es-MX": "Barra de pan",
        "fr": "Pain de mie", "de": "Laib", "it": "Pagnotta", "tr": "Somun",
        "ar": "رغيف", "he": "כיכר לחם", "hy": "Հաց", "ka": "პური",
        "pt": "Pão", "pl": "Bochenek", "cs": "Chléb", "sr": "Хлеб", "kk": "Нан"
    },
    "Круассан": {
        "en": "Croissant", "es": "Croissant", "es-MX": "Croissant",
        "fr": "Croissant", "de": "Croissant", "it": "Croissant", "tr": "Kruvasan",
        "ar": "كرواسان", "he": "קרואסון", "hy": "Կրուասան", "ka": "კრუასანი",
        "pt": "Croissant", "pl": "Rogalik", "cs": "Croissant", "sr": "Кроасан", "kk": "Круассан"
    },
    "Бублик": {
        "en": "Bagel", "es": "Rosquilla", "es-MX": "Panecillo",
        "fr": "Bagel", "de": "Bagel", "it": "Bagel", "tr": "Simit",
        "ar": "كعكة", "he": "בייגל", "hy": "Բեյգել", "ka": "ბეგელი",
        "pt": "Rosquinha", "pl": "Bajgiel", "cs": "Bůček", "sr": "Претцел", "kk": "Бублик"
    },
    "Пирог": {
        "en": "Pie", "es": "Pastel", "es-MX": "Pastel",
        "fr": "Tarte", "de": "Kuchen", "it": "Torta", "tr": "Turta",
        "ar": "فطيرة", "he": "פשטידה", "hy": "Տորթ", "ka": "ნამცხვარი",
        "pt": "Torta", "pl": "Ciasto", "cs": "Koláč", "sr": "Пита", "kk": "Пирог"
    },
    
    # ========== ТРАНСПОРТ ==========
    "Автобус": {
        "en": "Bus", "es": "Autobús", "es-MX": "Camión",
        "fr": "Bus", "de": "Bus", "it": "Autobus", "tr": "Otobüs",
        "ar": "حافلة", "he": "אוטובוס", "hy": "Ավտոբուս", "ka": "ავტობუსი",
        "pt": "Ônibus", "pl": "Autobus", "cs": "Autobus", "sr": "Аутобус", "kk": "Автобус"
    },
    "Троллейбус": {
        "en": "Trolleybus", "es": "Trolebús", "es-MX": "Trolebús",
        "fr": "Trolleybus", "de": "Oberleitungsbus", "it": "Filobus", "tr": "Troleybüs",
        "ar": "ترام", "he": "אוטובוס חשמלי", "hy": "Տրոլեյբուս", "ka": "ტროლეიბუსი",
        "pt": "Trólebus", "pl": "Trolejbus", "cs": "Trolejbus", "sr": "Тролейбус", "kk": "Троллейбус"
    },
    "Трамвай": {
        "en": "Tram", "es": "Tranvía", "es-MX": "Tranvía",
        "fr": "Tramway", "de": "Straßenbahn", "it": "Tram", "tr": "Tramvay",
        "ar": "ترام", "he": "חשמלית", "hy": "Տրամվայ", "ka": "ტრამვაი",
        "pt": "Bonde", "pl": "Tramwaj", "cs": "Tramvaj", "sr": "Трамвај", "kk": "Трамвай"
    },
    "Метро": {
        "en": "Metro", "es": "Metro", "es-MX": "Metro",
        "fr": "Métro", "de": "U-Bahn", "it": "Metro", "tr": "Metro",
        "ar": "مترو", "he": "רכבת תחתית", "hy": "Մետրո", "ka": "მეტრო",
        "pt": "Metrô", "pl": "Metro", "cs": "Metro", "sr": "Метро", "kk": "Метро"
    },
    "Такси": {
        "en": "Taxi", "es": "Taxi", "es-MX": "Taxi",
        "fr": "Taxi", "de": "Taxi", "it": "Taxi", "tr": "Taksi",
        "ar": "تاكسي", "he": "מונית", "hy": "Տաքսի", "ka": "ტაქსი",
        "pt": "Táxi", "pl": "Taksówka", "cs": "Taxi", "sr": "Такси", "kk": "Такси"
    },
    "Велосипед": {
        "en": "Bicycle", "es": "Bicicleta", "es-MX": "Bicicleta",
        "fr": "Vélo", "de": "Fahrrad", "it": "Bicicletta", "tr": "Bisiklet",
        "ar": "دراجة", "he": "אופניים", "hy": "Հեծանիվ", "ka": "ველოსიპედი",
        "pt": "Bicicleta", "pl": "Rower", "cs": "Kolo", "sr": "Бицикл", "kk": "Велосипед"
    },
    "Лимузин": {
        "en": "Limousine", "es": "Limosina", "es-MX": "Limosina",
        "fr": "Limousine", "de": "Limousine", "it": "Limousine", "tr": "Limuzin",
        "ar": "ليموزين", "he": "לימוזינה", "hy": "Լիմուզին", "ka": "ლიმუზინი",
        "pt": "Limousine", "pl": "Limuzyna", "cs": "Limuzína", "sr": "Лимузина", "kk": "Лимузин"
    },
    "Спортивный автомобиль": {
        "en": "Sports Car", "es": "Coche Deportivo", "es-MX": "Auto Deportivo",
        "fr": "Voiture de Sport", "de": "Sportwagen", "it": "Auto Sportiva", "tr": "Spor Araba",
        "ar": "سيارة رياضية", "he": "מכונית ספורט", "hy": "Սպորտային մեքենա", "ka": "სპორტული მანქანა",
        "pt": "Carro Esportivo", "pl": "Samochód Sportowy", "cs": "Sportovní Vůz", "sr": "Спортски аутомобил", "kk": "Спорттық автомобиль"
    },
    "Яхта": {
        "en": "Yacht", "es": "Yate", "es-MX": "Yate",
        "fr": "Yacht", "de": "Yacht", "it": "Yacht", "tr": "Yat",
        "ar": "يخت", "he": "יאכטה", "hy": "Նավակ", "ka": "იახტა",
        "pt": "Iate", "pl": "Jacht", "cs": "Jachta", "sr": "Јахта", "kk": "Яхта"
    },
    "Частный самолет": {
        "en": "Private Plane", "es": "Avión Privado", "es-MX": "Avión Privado",
        "fr": "Avion Privé", "de": "Privatflugzeug", "it": "Aereo Privato", "tr": "Özel Uçak",
        "ar": "طائرة خاصة", "he": "מטוס פרטי", "hy": "Մասնավոր ինքնաթիռ", "ka": "პრივატული თვითმფრინავი",
        "pt": "Avião Privado", "pl": "Samolot Prywatny", "cs": "Soukromé Letadlo", "sr": "Приватни авион", "kk": "Жеке ұшақ"
    },
    "Полицейская машина": {
        "en": "Police Car", "es": "Coche de Policía", "es-MX": "Patrulla",
        "fr": "Voiture de Police", "de": "Polizeiauto", "it": "Auto della Polizia", "tr": "Polis Arabası",
        "ar": "سيارة شرطة", "he": "מכונית משטרה", "hy": "Ոստիկանական մեքենա", "ka": "პოლიციის მანქანა",
        "pt": "Carro da Polícia", "pl": "Radiowóz", "cs": "Policejní Vůz", "sr": "Полицијски аутомобил", "kk": "Полиция машинасы"
    },
    "Пожарная машина": {
        "en": "Fire Truck", "es": "Camión de Bomberos", "es-MX": "Camión de Bomberos",
        "fr": "Camion de Pompiers", "de": "Feuerwehrwagen", "it": "Autopompa", "tr": "İtfaiye Aracı",
        "ar": "سيارة إطفاء", "he": "מכונית כיבוי", "hy": "Հրշեջ մեքենա", "ka": "ცეცხლმქმედი მანქანა",
        "pt": "Caminhão de Bombeiros", "pl": "Wóz Strażacki", "cs": "Hasičský Vůz", "sr": "Ватрогасни аутомобил", "kk": "Өрт машинасы"
    },
    "Скорая помощь": {
        "en": "Ambulance", "es": "Ambulancia", "es-MX": "Ambulancia",
        "fr": "Ambulance", "de": "Krankenwagen", "it": "Ambulanza", "tr": "Ambulans",
        "ar": "سيارة إسعاف", "he": "אמבולנס", "hy": "Շտապօգնության մեքենա", "ka": "სასწრაფო დახმარება",
        "pt": "Ambulância", "pl": "Karetka", "cs": "Sanitka", "sr": "Хитна помоћ", "kk": "Жедел жәрдем"
    },
    "Эвакуатор": {
        "en": "Tow Truck", "es": "Grúa", "es-MX": "Grúa",
        "fr": "Dépanneuse", "de": "Abschleppwagen", "it": "Carro Attrezzi", "tr": "Çekici",
        "ar": "سيارة سحب", "he": "מגרר", "hy": "Վերամբարձ", "ka": "ევაკუატორი",
        "pt": "Reboque", "pl": "Laweta", "cs": "Odtahovací Vůz", "sr": "Вуч", "kk": "Эвакуатор"
    },
    "Бульдозер": {
        "en": "Bulldozer", "es": "Bulldozer", "es-MX": "Bulldozer",
        "fr": "Bulldozer", "de": "Bulldozer", "it": "Bulldozer", "tr": "Buldozer",
        "ar": "جرافة", "he": "דחפור", "hy": "Բուլդոզեր", "ka": "ბულდოზერი",
        "pt": "Bulldozer", "pl": "Spycharka", "cs": "Buldozer", "sr": "Булдожер", "kk": "Бульдозер"
    },
    "Экскаватор": {
        "en": "Excavator", "es": "Excavadora", "es-MX": "Excavadora",
        "fr": "Excavatrice", "de": "Bagger", "it": "Escavatore", "tr": "Ekskavatör",
        "ar": "حفار", "he": "מחפר", "hy": "Էքսկավատոր", "ka": "ექსკავატორი",
        "pt": "Escavadeira", "pl": "Koparka", "cs": "Rypadlo", "sr": "Багер", "kk": "Экскаватор"
    },
    "Кран": {
        "en": "Crane", "es": "Grúa", "es-MX": "Grúa",
        "fr": "Grue", "de": "Kran", "it": "Gru", "tr": "Vinç",
        "ar": "رافعة", "he": "מנוף", "hy": "Արշավ", "ka": "წამყვანი",
        "pt": "Guindaste", "pl": "Dźwig", "cs": "Jeřáb", "sr": "Дизалица", "kk": "Кран"
    },
    "Самолет": {
        "en": "Airplane", "es": "Avión", "es-MX": "Avión",
        "fr": "Avion", "de": "Flugzeug", "it": "Aereo", "tr": "Uçak",
        "ar": "طائرة", "he": "מטוס", "hy": "Ինքնաթիռ", "ka": "თვითმფრინავი",
        "pt": "Avião", "pl": "Samolot", "cs": "Letadlo", "sr": "Авион", "kk": "Ұшақ"
    },
    "Вертолет": {
        "en": "Helicopter", "es": "Helicóptero", "es-MX": "Helicóptero",
        "fr": "Hélicoptère", "de": "Hubschrauber", "it": "Elicottero", "tr": "Helikopter",
        "ar": "مروحية", "he": "מסוק", "hy": "Ուղղաթիռ", "ka": "ვერტმფრენი",
        "pt": "Helicóptero", "pl": "Śmigłowiec", "cs": "Vrtulník", "sr": "Хеликоптер", "kk": "Тікұшақ"
    },
    "Корабль": {
        "en": "Ship", "es": "Barco", "es-MX": "Barco",
        "fr": "Navire", "de": "Schiff", "it": "Nave", "tr": "Gemi",
        "ar": "سفينة", "he": "ספינה", "hy": "Նավ", "ka": "გემი",
        "pt": "Navio", "pl": "Statek", "cs": "Loď", "sr": "Брод", "kk": "Кеме"
    },
    "Катер": {
        "en": "Boat", "es": "Bote", "es-MX": "Lancha",
        "fr": "Bateau", "de": "Boot", "it": "Barca", "tr": "Tekne",
        "ar": "قارب", "he": "סירה", "hy": "Նավակ", "ka": "ნავი",
        "pt": "Barco", "pl": "Łódź", "cs": "Člun", "sr": "Чамац", "kk": "Қайық"
    },
    "Лодка": {
        "en": "Sailboat", "es": "Velero", "es-MX": "Velero",
        "fr": "Voilier", "de": "Segelboot", "it": "Barca a Vela", "tr": "Yelkenli",
        "ar": "قارب شراعي", "he": "ספינת מפרש", "hy": "Արշավակ", "ka": "ნავი",
        "pt": "Barco a Vela", "pl": "Żaglówka", "cs": "Plachetnice", "sr": "Једрењак", "kk": "Қайық"
    },
    "Парусник": {
        "en": "Sailboat", "es": "Velero", "es-MX": "Velero",
        "fr": "Voilier", "de": "Segelschiff", "it": "Vela", "tr": "Yelkenli",
        "ar": "سفينة شراعية", "he": "ספינת מפרש", "hy": "Արշավակ", "ka": "ნავი",
        "pt": "Veleiro", "pl": "Żaglowiec", "cs": "Plachetnice", "sr": "Једрењак", "kk": "Желкенді кеме"
    },
    "Поезд": {
        "en": "Train", "es": "Tren", "es-MX": "Tren",
        "fr": "Train", "de": "Zug", "it": "Treno", "tr": "Tren",
        "ar": "قطار", "he": "רכבת", "hy": "Գնացք", "ka": "მატარებელი",
        "pt": "Trem", "pl": "Pociąg", "cs": "Vlak", "sr": "Воз", "kk": "Пойыз"
    },
    "Электричка": {
        "en": "Electric Train", "es": "Tren Eléctrico", "es-MX": "Tren Eléctrico",
        "fr": "Train Électrique", "de": "E-Bahn", "it": "Treno Elettrico", "tr": "Elektrikli Tren",
        "ar": "قطار كهربائي", "he": "רכבת חשמלית", "hy": "Էլեկտրական գնացք", "ka": "ელექტროვაგონი",
        "pt": "Trem Elétrico", "pl": "Pociąg Elektryczny", "cs": "Elektrický Vlak", "sr": "Електрични воз", "kk": "Электрлік пойыз"
    },
    
    # ========== РАСТЕНИЯ ==========
    "Роза": {
        "en": "Rose", "es": "Rosa", "es-MX": "Rosa",
        "fr": "Rose", "de": "Rose", "it": "Rosa", "tr": "Gül",
        "ar": "وردة", "he": "ורד", "hy": "Վարդ", "ka": "ვარდი",
        "pt": "Rosa", "pl": "Róża", "cs": "Růže", "sr": "Ружа", "kk": "Раушан"
    },
    "Тюльпан": {
        "en": "Tulip", "es": "Tulipán", "es-MX": "Tulipán",
        "fr": "Tulipe", "de": "Tulpe", "it": "Tulipano", "tr": "Lale",
        "ar": "خزامى", "he": "צבעוני", "hy": "Վարդակակաչ", "ka": "ტიტები",
        "pt": "Tulipa", "pl": "Tulipan", "cs": "Tulipán", "sr": "Лала", "kk": "Қызғалдақ"
    },
    "Ромашка": {
        "en": "Daisy", "es": "Margarita", "es-MX": "Margarita",
        "fr": "Pâquerette", "de": "Gänseblümchen", "it": "Margherita", "tr": "Papatya",
        "ar": "أقحوان", "he": "חיננית", "hy": "Մարգարիտ", "ka": "მარგარიტა",
        "pt": "Margarida", "pl": "Stokrotka", "cs": "Sedmikráska", "sr": "Маргарита", "kk": "Ромашка"
    },
    "Лилия": {
        "en": "Lily", "es": "Lirio", "es-MX": "Lirio",
        "fr": "Lys", "de": "Lilie", "it": "Giglio", "tr": "Zambak",
        "ar": "زنبق", "he": "שושן", "hy": "Լիլի", "ka": "ლილია",
        "pt": "Lírio", "pl": "Lilia", "cs": "Lilie", "sr": "Љиљан", "kk": "Лилия"
    },
    "Подсолнух": {
        "en": "Sunflower", "es": "Girasol", "es-MX": "Girasol",
        "fr": "Tournesol", "de": "Sonnenblume", "it": "Girasole", "tr": "Ayçiçeği",
        "ar": "عباد الشمس", "he": "חמניות", "hy": "Արևածաղիկ", "ka": "მზისმიერი",
        "pt": "Girassol", "pl": "Słonecznik", "cs": "Slunečnice", "sr": "Сунцокрет", "kk": "Күнбағыс"
    },
    "Одуванчик": {
        "en": "Dandelion", "es": "Diente de León", "es-MX": "Diente de León",
        "fr": "Pissenlit", "de": "Löwenzahn", "it": "Tarassaco", "tr": "Karahindiba",
        "ar": "هندباء", "he": "שן הארי", "hy": "Մոլորակ", "ka": "სათაური",
        "pt": "Dente-de-Leão", "pl": "Mniszek", "cs": "Pampeliška", "sr": "Маслачак", "kk": "Тоқсанбасар"
    },
    "Дуб": {
        "en": "Oak", "es": "Roble", "es-MX": "Roble",
        "fr": "Chêne", "de": "Eiche", "it": "Quercia", "tr": "Meşe",
        "ar": "بلوط", "he": "אלון", "hy": "Կաղնի", "ka": "მუხა",
        "pt": "Carvalho", "pl": "Dąb", "cs": "Dub", "sr": "Храст", "kk": "Емен"
    },
    "Береза": {
        "en": "Birch", "es": "Abedul", "es-MX": "Abedul",
        "fr": "Bouleau", "de": "Birke", "it": "Betulla", "tr": "Huş",
        "ar": "بتولا", "he": "ליבנה", "hy": "Կեչի", "ka": "თეთრი",
        "pt": "Bétula", "pl": "Brzoza", "cs": "Bříza", "sr": "Бреза", "kk": "Қайың"
    },
    "Сосна": {
        "en": "Pine", "es": "Pino", "es-MX": "Pino",
        "fr": "Pin", "de": "Kiefer", "it": "Pino", "tr": "Çam",
        "ar": "صنوبر", "he": "אורן", "hy": "Սոճի", "ka": "ფიჭვი",
        "pt": "Pinheiro", "pl": "Sosna", "cs": "Borovice", "sr": "Бор", "kk": "Қарағай"
    },
    "Ель": {
        "en": "Spruce", "es": "Abeto", "es-MX": "Abeto",
        "fr": "Épicéa", "de": "Fichte", "it": "Abete", "tr": "Ladin",
        "ar": "تنوب", "he": "אשוח", "hy": "Եղևնի", "ka": "ნაძვი",
        "pt": "Abeto", "pl": "Świerk", "cs": "Smrk", "sr": "Смрека", "kk": "Шырша"
    },
    "Клен": {
        "en": "Maple", "es": "Arce", "es-MX": "Arce",
        "fr": "Érable", "de": "Ahorn", "it": "Acero", "tr": "Akçaağaç",
        "ar": "قيقب", "he": "אדר", "hy": "Մայրի", "ka": "ნეკერჩხალი",
        "pt": "Bordo", "pl": "Klon", "cs": "Javor", "sr": "Јавор", "kk": "Үйеңкі"
    },
    "Яблоня": {
        "en": "Apple Tree", "es": "Manzano", "es-MX": "Manzano",
        "fr": "Pommier", "de": "Apfelbaum", "it": "Melo", "tr": "Elma Ağacı",
        "ar": "شجرة تفاح", "he": "עץ תפוח", "hy": "Խնձորենի", "ka": "ვაშლის ხე",
        "pt": "Macieira", "pl": "Jabłoń", "cs": "Jabloň", "sr": "Јабука", "kk": "Алма ағашы"
    },
    "Кактус": {
        "en": "Cactus", "es": "Cactus", "es-MX": "Cactus",
        "fr": "Cactus", "de": "Kaktus", "it": "Cactus", "tr": "Kaktüs",
        "ar": "صبار", "he": "קקטוס", "hy": "Կակտուս", "ka": "კაქტუსი",
        "pt": "Cacto", "pl": "Kaktus", "cs": "Kaktus", "sr": "Кактус", "kk": "Кактус"
    },
    "Фикус": {
        "en": "Ficus", "es": "Ficus", "es-MX": "Ficus",
        "fr": "Ficus", "de": "Ficus", "it": "Ficus", "tr": "Fikus",
        "ar": "توت", "he": "פיקוס", "hy": "Ֆիկուս", "ka": "ფიკუსი",
        "pt": "Ficus", "pl": "Fikus", "cs": "Fikus", "sr": "Фикус", "kk": "Фикус"
    },
    "Алоэ": {
        "en": "Aloe", "es": "Aloe", "es-MX": "Aloe",
        "fr": "Aloès", "de": "Aloe", "it": "Aloe", "tr": "Aloe",
        "ar": "صبار", "he": "אלוי", "hy": "Ալոե", "ka": "ალოე",
        "pt": "Aloe", "pl": "Aloes", "cs": "Aloe", "sr": "Алое", "kk": "Алоэ"
    },
    "Фиалка": {
        "en": "Violet", "es": "Violeta", "es-MX": "Violeta",
        "fr": "Violette", "de": "Veilchen", "it": "Viola", "tr": "Menekşe",
        "ar": "بنفسج", "he": "סגול", "hy": "Մանուշակ", "ka": "ია",
        "pt": "Violeta", "pl": "Fiołek", "cs": "Fialka", "sr": "Љубичица", "kk": "Фиалка"
    },
    "Герань": {
        "en": "Geranium", "es": "Geranio", "es-MX": "Geranio",
        "fr": "Géranium", "de": "Geranie", "it": "Geranio", "tr": "Sardunya",
        "ar": "إبرة الراعي", "he": "גרניום", "hy": "Գերանիում", "ka": "გერანიუმი",
        "pt": "Gerânio", "pl": "Pelargonia", "cs": "Pelargonie", "sr": "Зеран", "kk": "Герань"
    },
    "Шиповник": {
        "en": "Rosehip", "es": "Escaramujo", "es-MX": "Rosa Mosqueta",
        "fr": "Cynorrhodon", "de": "Hagebutte", "it": "Rosa Canina", "tr": "Kuşburnu",
        "ar": "ورد بري", "he": "ורד הכלב", "hy": "Աղավնի", "ka": "ვარდი",
        "pt": "Rosa Mosqueta", "pl": "Dzika Róża", "cs": "Šípková Růže", "sr": "Шипак", "kk": "Доңғалақ"
    },
    "Сирень": {
        "en": "Lilac", "es": "Lila", "es-MX": "Lila",
        "fr": "Lilas", "de": "Flieder", "it": "Lillà", "tr": "Leylak",
        "ar": "أرجوان", "he": "לילך", "hy": "Մանուշակ", "ka": "ია",
        "pt": "Lilás", "pl": "Bez", "cs": "Šeřík", "sr": "Јоргован", "kk": "Сирень"
    },
    
    # ========== ПРОФЕССИИ ==========
    "Врач": {
        "en": "Doctor", "es": "Médico", "es-MX": "Doctor",
        "fr": "Médecin", "de": "Arzt", "it": "Medico", "tr": "Doktor",
        "ar": "طبيب", "he": "רופא", "hy": "Բժիշկ", "ka": "ექიმი",
        "pt": "Médico", "pl": "Lekarz", "cs": "Lékař", "sr": "Лекар", "kk": "Дәрігер"
    },
    "Учитель": {
        "en": "Teacher", "es": "Maestro", "es-MX": "Maestro",
        "fr": "Enseignant", "de": "Lehrer", "it": "Insegnante", "tr": "Öğretmen",
        "ar": "معلم", "he": "מורה", "hy": "Ուսուցիչ", "ka": "მასწავლებელი",
        "pt": "Professor", "pl": "Nauczyciel", "cs": "Učitel", "sr": "Учитељ", "kk": "Мұғалім"
    },
    "Полицейский": {
        "en": "Police Officer", "es": "Policía", "es-MX": "Policía",
        "fr": "Policier", "de": "Polizist", "it": "Poliziotto", "tr": "Polis",
        "ar": "شرطي", "he": "שוטר", "hy": "Ոստիկան", "ka": "პოლიციელი",
        "pt": "Policial", "pl": "Policjant", "cs": "Policista", "sr": "Полицајац", "kk": "Полиция"
    },
    "Пожарный": {
        "en": "Firefighter", "es": "Bombero", "es-MX": "Bombero",
        "fr": "Pompier", "de": "Feuerwehrmann", "it": "Pompiere", "tr": "İtfaiyeci",
        "ar": "رجل إطفاء", "he": "כבאי", "hy": "Հրշեջ", "ka": "მეხანძრე",
        "pt": "Bombeiro", "pl": "Strażak", "cs": "Hasič", "sr": "Ватрогасац", "kk": "Өрт сөндіруші"
    },
    "Повар": {
        "en": "Cook", "es": "Cocinero", "es-MX": "Chef",
        "fr": "Cuisinier", "de": "Koch", "it": "Cuoco", "tr": "Aşçı",
        "ar": "طاه", "he": "טבח", "hy": "Խոհարար", "ka": "მზარეული",
        "pt": "Cozinheiro", "pl": "Kucharz", "cs": "Kuchař", "sr": "Кувар", "kk": "Аспазшы"
    },
    "Строитель": {
        "en": "Builder", "es": "Constructor", "es-MX": "Albañil",
        "fr": "Constructeur", "de": "Bauer", "it": "Costruttore", "tr": "İnşaatçı",
        "ar": "بناء", "he": "בונה", "hy": "Շինարար", "ka": "მშენებელი",
        "pt": "Construtor", "pl": "Budowniczy", "cs": "Stavebník", "sr": "Грађевинар", "kk": "Құрылысшы"
    },
    "Водитель": {
        "en": "Driver", "es": "Conductor", "es-MX": "Chofer",
        "fr": "Chauffeur", "de": "Fahrer", "it": "Autista", "tr": "Şoför",
        "ar": "سائق", "he": "נהג", "hy": "Վարորդ", "ka": "მძღოლი",
        "pt": "Motorista", "pl": "Kierowca", "cs": "Řidič", "sr": "Возач", "kk": "Жүргізуші"
    },
    "Продавец": {
        "en": "Seller", "es": "Vendedor", "es-MX": "Vendedor",
        "fr": "Vendeur", "de": "Verkäufer", "it": "Venditore", "tr": "Satıcı",
        "ar": "بائع", "he": "מוכר", "hy": "Վաճառող", "ka": "გამყიდველი",
        "pt": "Vendedor", "pl": "Sprzedawca", "cs": "Prodavač", "sr": "Продавац", "kk": "Сатушы"
    },
    "Парикмахер": {
        "en": "Hairdresser", "es": "Peluquero", "es-MX": "Estilista",
        "fr": "Coiffeur", "de": "Friseur", "it": "Parrucchiere", "tr": "Kuaför",
        "ar": "مصفف شعر", "he": "מעצב שיער", "hy": "Վարսահարդար", "ka": "პარიკმახერი",
        "pt": "Cabeleireiro", "pl": "Fryzjer", "cs": "Kadeřník", "sr": "Фризер", "kk": "Шашқұрастырушы"
    },
    "Художник": {
        "en": "Artist", "es": "Artista", "es-MX": "Artista",
        "fr": "Artiste", "de": "Künstler", "it": "Artista", "tr": "Sanatçı",
        "ar": "فنان", "he": "אמן", "hy": "Նկարիչ", "ka": "მხატვარი",
        "pt": "Artista", "pl": "Artysta", "cs": "Umělec", "sr": "Уметник", "kk": "Суретші"
    },
    "Музыкант": {
        "en": "Musician", "es": "Músico", "es-MX": "Músico",
        "fr": "Musicien", "de": "Musiker", "it": "Musicista", "tr": "Müzisyen",
        "ar": "موسيقي", "he": "מוזיקאי", "hy": "Երաժիշտ", "ka": "მუსიკოსი",
        "pt": "Músico", "pl": "Muzyk", "cs": "Hudebník", "sr": "Музичар", "kk": "Музыкант"
    },
    "Программист": {
        "en": "Programmer", "es": "Programador", "es-MX": "Programador",
        "fr": "Programmeur", "de": "Programmierer", "it": "Programmatore", "tr": "Programcı",
        "ar": "مبرمج", "he": "מתכנת", "hy": "Ծրագրավորող", "ka": "პროგრამისტი",
        "pt": "Programador", "pl": "Programista", "cs": "Programátor", "sr": "Програмер", "kk": "Бағдарламашы"
    },
    "Космонавт": {
        "en": "Astronaut", "es": "Astronauta", "es-MX": "Astronauta",
        "fr": "Astronaute", "de": "Astronaut", "it": "Astronauta", "tr": "Astronot",
        "ar": "رائد فضاء", "he": "אסטרונאוט", "hy": "Աստղագնաց", "ka": "კოსმონავტი",
        "pt": "Astronauta", "pl": "Astronauta", "cs": "Astronaut", "sr": "Астронаут", "kk": "Ғарышкер"
    },
    "Пилот": {
        "en": "Pilot", "es": "Piloto", "es-MX": "Piloto",
        "fr": "Pilote", "de": "Pilot", "it": "Pilota", "tr": "Pilot",
        "ar": "طيار", "he": "טייס", "hy": "Օդաչու", "ka": "პილოტი",
        "pt": "Piloto", "pl": "Pilot", "cs": "Pilot", "sr": "Пилот", "kk": "Ұшқыш"
    },
    "Моряк": {
        "en": "Sailor", "es": "Marinero", "es-MX": "Marinero",
        "fr": "Marin", "de": "Seemann", "it": "Marinaio", "tr": "Denizci",
        "ar": "بحار", "he": "ימאי", "hy": "Նավաստի", "ka": "მეზღვაური",
        "pt": "Marinheiro", "pl": "Marynarz", "cs": "Námořník", "sr": "Морнар", "kk": "Теңізші"
    },
    "Фермер": {
        "en": "Farmer", "es": "Granjero", "es-MX": "Campesino",
        "fr": "Agriculteur", "de": "Landwirt", "it": "Agricoltore", "tr": "Çiftçi",
        "ar": "مزارع", "he": "חקלאי", "hy": "Հողագործ", "ka": "ფერმერი",
        "pt": "Fazendeiro", "pl": "Rolnik", "cs": "Farmář", "sr": "Фармер", "kk": "Фермер"
    },
    "Ветеринар": {
        "en": "Veterinarian", "es": "Veterinario", "es-MX": "Veterinario",
        "fr": "Vétérinaire", "de": "Tierarzt", "it": "Veterinario", "tr": "Veteriner",
        "ar": "طبيب بيطري", "he": "וטרינר", "hy": "Անասնաբույժ", "ka": "ვეტერინარი",
        "pt": "Veterinário", "pl": "Weterynarz", "cs": "Veterinář", "sr": "Ветеринар", "kk": "Ветеринар"
    },
    "Почтальон": {
        "en": "Postman", "es": "Cartero", "es-MX": "Cartero",
        "fr": "Facteur", "de": "Briefträger", "it": "Postino", "tr": "Postacı",
        "ar": "ساعي البريد", "he": "דוור", "hy": "Փոստատար", "ka": "ფოსტალიონი",
        "pt": "Carteiro", "pl": "Listonosz", "cs": "Poštovní Doručovatel", "sr": "Поштар", "kk": "Пошташы"
    },
    
    # ========== МЕДИЦИНА: ЧАСТИ ТЕЛА ==========
    "Голова": {
        "en": "Head", "es": "Cabeza", "es-MX": "Cabeza",
        "fr": "Tête", "de": "Kopf", "it": "Testa", "tr": "Kafa",
        "ar": "رأس", "he": "ראש", "hy": "Գլուխ", "ka": "თავი",
        "pt": "Cabeça", "pl": "Głowa", "cs": "Hlava", "sr": "Глава", "kk": "Бас"
    },
    "Рука": {
        "en": "Hand", "es": "Mano", "es-MX": "Mano",
        "fr": "Main", "de": "Hand", "it": "Mano", "tr": "El",
        "ar": "يد", "he": "יד", "hy": "Ձեռք", "ka": "ხელი",
        "pt": "Mão", "pl": "Ręka", "cs": "Ruka", "sr": "Рука", "kk": "Қол"
    },
    "Нога": {
        "en": "Leg", "es": "Pierna", "es-MX": "Pierna",
        "fr": "Jambe", "de": "Bein", "it": "Gamba", "tr": "Bacak",
        "ar": "ساق", "he": "רגל", "hy": "Ոտք", "ka": "ფეხი",
        "pt": "Perna", "pl": "Noga", "cs": "Noha", "sr": "Нога", "kk": "Аяқ"
    },
    "Живот": {
        "en": "Stomach", "es": "Estómago", "es-MX": "Estómago",
        "fr": "Ventre", "de": "Bauch", "it": "Stomaco", "tr": "Mide",
        "ar": "بطن", "he": "בטן", "hy": "Որովայն", "ka": "მუცელი",
        "pt": "Estômago", "pl": "Brzuch", "cs": "Břicho", "sr": "Стомак", "kk": "Асқазан"
    },
    "Спина": {
        "en": "Back", "es": "Espalda", "es-MX": "Espalda",
        "fr": "Dos", "de": "Rücken", "it": "Schiena", "tr": "Sırt",
        "ar": "ظهر", "he": "גב", "hy": "Մեջք", "ka": "ზურგი",
        "pt": "Costas", "pl": "Plecy", "cs": "Záda", "sr": "Леђа", "kk": "Арқа"
    },
    "Плечо": {
        "en": "Shoulder", "es": "Hombro", "es-MX": "Hombro",
        "fr": "Épaule", "de": "Schulter", "it": "Spalla", "tr": "Omuz",
        "ar": "كتف", "he": "כתף", "hy": "Ուս", "ka": "მხრები",
        "pt": "Ombro", "pl": "Ramię", "cs": "Rameno", "sr": "Раме", "kk": "Иық"
    },
    "Колено": {
        "en": "Knee", "es": "Rodilla", "es-MX": "Rodilla",
        "fr": "Genou", "de": "Knie", "it": "Ginocchio", "tr": "Diz",
        "ar": "ركبة", "he": "ברך", "hy": "Ծունկ", "ka": "მუხლი",
        "pt": "Joelho", "pl": "Kolano", "cs": "Koleno", "sr": "Колено", "kk": "Тізе"
    },
    "Локоть": {
        "en": "Elbow", "es": "Codo", "es-MX": "Codo",
        "fr": "Coude", "de": "Ellbogen", "it": "Gomito", "tr": "Dirsek",
        "ar": "مرفق", "he": "מרפק", "hy": "Արմունկ", "ka": "იდაყვი",
        "pt": "Cotovelo", "pl": "Łokieć", "cs": "Loket", "sr": "Лакат", "kk": "Шынтақ"
    },
    "Палец": {
        "en": "Finger", "es": "Dedo", "es-MX": "Dedo",
        "fr": "Doigt", "de": "Finger", "it": "Dito", "tr": "Parmak",
        "ar": "إصبع", "he": "אצבע", "hy": "Մատ", "ka": "თითი",
        "pt": "Dedo", "pl": "Palec", "cs": "Prst", "sr": "Прст", "kk": "Саусақ"
    },
    "Нос": {
        "en": "Nose", "es": "Nariz", "es-MX": "Nariz",
        "fr": "Nez", "de": "Nase", "it": "Naso", "tr": "Burun",
        "ar": "أنف", "he": "אף", "hy": "Քիթ", "ka": "ცხვირი",
        "pt": "Nariz", "pl": "Nos", "cs": "Nos", "sr": "Нос", "kk": "Мұрын"
    },
    "Глаз": {
        "en": "Eye", "es": "Ojo", "es-MX": "Ojo",
        "fr": "Œil", "de": "Auge", "it": "Occhio", "tr": "Göz",
        "ar": "عين", "he": "עין", "hy": "Աչք", "ka": "თვალი",
        "pt": "Olho", "pl": "Oko", "cs": "Oko", "sr": "Око", "kk": "Көз"
    },
    "Ухо": {
        "en": "Ear", "es": "Oreja", "es-MX": "Oreja",
        "fr": "Oreille", "de": "Ohr", "it": "Orecchio", "tr": "Kulak",
        "ar": "أذن", "he": "אוזן", "hy": "Ականջ", "ka": "ყური",
        "pt": "Orelha", "pl": "Ucho", "cs": "Ucho", "sr": "Уво", "kk": "Құлақ"
    },
    "Рот": {
        "en": "Mouth", "es": "Boca", "es-MX": "Boca",
        "fr": "Bouche", "de": "Mund", "it": "Bocca", "tr": "Ağız",
        "ar": "فم", "he": "פה", "hy": "Բերան", "ka": "პირი",
        "pt": "Boca", "pl": "Usta", "cs": "Ústa", "sr": "Уста", "kk": "Ауыз"
    },
    
    # ========== МЕДИЦИНА: В БОЛЬНИЦЕ ==========
    "Больница": {
        "en": "Hospital", "es": "Hospital", "es-MX": "Hospital",
        "fr": "Hôpital", "de": "Krankenhaus", "it": "Ospedale", "tr": "Hastane",
        "ar": "مستشفى", "he": "בית חולים", "hy": "Հիվանդանոց", "ka": "საავადმყოფო",
        "pt": "Hospital", "pl": "Szpital", "cs": "Nemocnice", "sr": "Болница", "kk": "Аурухана"
    },
    "Кабинет": {
        "en": "Office", "es": "Consultorio", "es-MX": "Consultorio",
        "fr": "Cabinet", "de": "Praxis", "it": "Studio", "tr": "Muayenehane",
        "ar": "عيادة", "he": "משרד", "hy": "Բաժանմունք", "ka": "ოფისი",
        "pt": "Consultório", "pl": "Gabinet", "cs": "Ordinace", "sr": "Ординација", "kk": "Кабинет"
    },
    "Рентген": {
        "en": "X-ray", "es": "Rayos X", "es-MX": "Rayos X",
        "fr": "Radiographie", "de": "Röntgen", "it": "Raggi X", "tr": "Röntgen",
        "ar": "أشعة إكس", "he": "צילום רנטגן", "hy": "Ռենտգեն", "ka": "რენტგენი",
        "pt": "Raio X", "pl": "Rentgen", "cs": "Rentgen", "sr": "Рентген", "kk": "Рентген"
    },
    "Шприц": {
        "en": "Syringe", "es": "Jeringa", "es-MX": "Jeringa",
        "fr": "Seringue", "de": "Spritze", "it": "Siringa", "tr": "Şırınga",
        "ar": "محقن", "he": "מזרק", "hy": "Շպրից", "ka": "შპრიცი",
        "pt": "Seringa", "pl": "Strzykawka", "cs": "Stříkačka", "sr": "Шприц", "kk": "Шприц"
    },
    "Таблетки": {
        "en": "Pills", "es": "Pastillas", "es-MX": "Pastillas",
        "fr": "Pilules", "de": "Tabletten", "it": "Pastiglie", "tr": "Hap",
        "ar": "أقراص", "he": "גלולות", "hy": "Թաբլետկաներ", "ka": "ტაბლეტები",
        "pt": "Comprimidos", "pl": "Tabletki", "cs": "Tablety", "sr": "Таблете", "kk": "Таблеткалар"
    },
    "Бинт": {
        "en": "Bandage", "es": "Vendaje", "es-MX": "Vendaje",
        "fr": "Bandage", "de": "Verband", "it": "Benda", "tr": "Bandaj",
        "ar": "ضمادة", "he": "תחבושת", "hy": "Պարտակ", "ka": "ბინტი",
        "pt": "Atadura", "pl": "Bandaż", "cs": "Obvaz", "sr": "Завој", "kk": "Таңу"
    },
    "Термометр": {
        "en": "Thermometer", "es": "Termómetro", "es-MX": "Termómetro",
        "fr": "Thermomètre", "de": "Thermometer", "it": "Termometro", "tr": "Termometre",
        "ar": "ميزان حرارة", "he": "מדחום", "hy": "Ջերմաչափ", "ka": "თერმომეტრი",
        "pt": "Termômetro", "pl": "Termometr", "cs": "Teploměr", "sr": "Термометар", "kk": "Термометр"
    },
    "Стетоскоп": {
        "en": "Stethoscope", "es": "Estetoscopio", "es-MX": "Estetoscopio",
        "fr": "Stéthoscope", "de": "Stethoskop", "it": "Stetoscopio", "tr": "Stetoskop",
        "ar": "سماعة طبية", "he": "סטטוסקופ", "hy": "Ստետոսկոպ", "ka": "სტეტოსკოპი",
        "pt": "Estetoscópio", "pl": "Stetoskop", "cs": "Stetoskop", "sr": "Стетоскоп", "kk": "Стетоскоп"
    },
    
    # ========== МЕДИЦИНА: ВРАЧИ ==========
    "Терапевт": {
        "en": "Therapist", "es": "Terapeuta", "es-MX": "Terapeuta",
        "fr": "Thérapeute", "de": "Therapeut", "it": "Terapeuta", "tr": "Terapist",
        "ar": "معالج", "he": "מטפל", "hy": "Թերապևտ", "ka": "თერაპევტი",
        "pt": "Terapeuta", "pl": "Terapeuta", "cs": "Terapeut", "sr": "Терапеут", "kk": "Терапевт"
    },
    "Хирург": {
        "en": "Surgeon", "es": "Cirujano", "es-MX": "Cirujano",
        "fr": "Chirurgien", "de": "Chirurg", "it": "Chirurgo", "tr": "Cerrah",
        "ar": "جراح", "he": "מנתח", "hy": "Վիրաբույժ", "ka": "ქირურგი",
        "pt": "Cirurgião", "pl": "Chirurg", "cs": "Chirurg", "sr": "Хирург", "kk": "Хирург"
    },
    "Стоматолог": {
        "en": "Dentist", "es": "Dentista", "es-MX": "Dentista",
        "fr": "Dentiste", "de": "Zahnarzt", "it": "Dentista", "tr": "Diş Hekimi",
        "ar": "طبيب أسنان", "he": "רופא שיניים", "hy": "Ատամնաբույժ", "ka": "სტომატოლოგი",
        "pt": "Dentista", "pl": "Dentysta", "cs": "Zubní Lékař", "sr": "Стоматолог", "kk": "Стоматолог"
    },
    "Педиатр": {
        "en": "Pediatrician", "es": "Pediatra", "es-MX": "Pediatra",
        "fr": "Pédiatre", "de": "Kinderarzt", "it": "Pediatra", "tr": "Pediatri",
        "ar": "طبيب أطفال", "he": "רופא ילדים", "hy": "Մանկաբույժ", "ka": "პედიატრი",
        "pt": "Pediatra", "pl": "Pediatra", "cs": "Pediatr", "sr": "Педијатар", "kk": "Педиатр"
    },
    "Окулист": {
        "en": "Ophthalmologist", "es": "Oftalmólogo", "es-MX": "Oftalmólogo",
        "fr": "Ophtalmologue", "de": "Augenarzt", "it": "Oftalmologo", "tr": "Göz Doktoru",
        "ar": "طبيب عيون", "he": "רופא עיניים", "hy": "Աչքաբույժ", "ka": "ოფთალმოლოგი",
        "pt": "Oftalmologista", "pl": "Okulista", "cs": "Oční Lékař", "sr": "Офталмолог", "kk": "Окулист"
    },
    "ЛОР": {
        "en": "ENT Doctor", "es": "Otorrinolaringólogo", "es-MX": "Otorrinolaringólogo",
        "fr": "ORL", "de": "HNO-Arzt", "it": "Otorinolaringoiatra", "tr": "KBB Doktoru",
        "ar": "طبيب الأنف والأذن", "he": "רופא א.א.ג", "hy": "Ուս-կոկորդ-քիթ", "ka": "ლორ",
        "pt": "Otorrinolaringologista", "pl": "Laryngolog", "cs": "ORL Lékař", "sr": "ЛОР", "kk": "ЛОР"
    },
    
    # ========== НА УЛИЦЕ: В САДУ ==========
    "Дерево": {
        "en": "Tree", "es": "Árbol", "es-MX": "Árbol",
        "fr": "Arbre", "de": "Baum", "it": "Albero", "tr": "Ağaç",
        "ar": "شجرة", "he": "עץ", "hy": "Ծառ", "ka": "ხე",
        "pt": "Árvore", "pl": "Drzewo", "cs": "Strom", "sr": "Дрво", "kk": "Ағаш"
    },
    "Цветок": {
        "en": "Flower", "es": "Flor", "es-MX": "Flor",
        "fr": "Fleur", "de": "Blume", "it": "Fiore", "tr": "Çiçek",
        "ar": "زهرة", "he": "פרח", "hy": "Ծաղիկ", "ka": "ყვავილი",
        "pt": "Flor", "pl": "Kwiat", "cs": "Květ", "sr": "Цвет", "kk": "Гүл"
    },
    "Трава": {
        "en": "Grass", "es": "Hierba", "es-MX": "Pasto",
        "fr": "Herbe", "de": "Gras", "it": "Erba", "tr": "Çim",
        "ar": "عشب", "he": "דשא", "hy": "Խոտ", "ka": "ბალახი",
        "pt": "Grama", "pl": "Trawa", "cs": "Tráva", "sr": "Трава", "kk": "Шөп"
    },
    "Лейка": {
        "en": "Watering Can", "es": "Regadera", "es-MX": "Regadera",
        "fr": "Arrosoir", "de": "Gießkanne", "it": "Annaffiatoio", "tr": "Sulama Kabı",
        "ar": "علبة الري", "he": "משפך", "hy": "Ջրաման", "ka": "მოსარწყავი",
        "pt": "Regador", "pl": "Konewka", "cs": "Konev", "sr": "Каница", "kk": "Суағыш"
    },
    "Грабли": {
        "en": "Rake", "es": "Rastrillo", "es-MX": "Rastrillo",
        "fr": "Râteau", "de": "Rechen", "it": "Rastrello", "tr": "Tırmık",
        "ar": "مشط الحديقة", "he": "מגרפה", "hy": "Մանգաղ", "ka": "კოჭკოჭი",
        "pt": "Ancinho", "pl": "Grabie", "cs": "Hrábě", "sr": "Грабље", "kk": "Шығыршық"
    },
    "Лопата": {
        "en": "Shovel", "es": "Pala", "es-MX": "Pala",
        "fr": "Pelle", "de": "Schaufel", "it": "Pala", "tr": "Kürek",
        "ar": "مجرفة", "he": "את חפירה", "hy": "Բահ", "ka": "ნიჩაბი",
        "pt": "Pá", "pl": "Łopata", "cs": "Lopata", "sr": "Лопата", "kk": "Күрек"
    },
    "Забор": {
        "en": "Fence", "es": "Valla", "es-MX": "Cerca",
        "fr": "Clôture", "de": "Zaun", "it": "Recinto", "tr": "Çit",
        "ar": "سياج", "he": "גדר", "hy": "Ցանկապատ", "ka": "გალავანი",
        "pt": "Cerca", "pl": "Płot", "cs": "Plot", "sr": "Ограда", "kk": "Тоға"
    },
    "Качели": {
        "en": "Swing", "es": "Columpio", "es-MX": "Columpio",
        "fr": "Balançoire", "de": "Schaukel", "it": "Altalena", "tr": "Salıncak",
        "ar": "أرجوحة", "he": "נדנדה", "hy": "Ճոճանակ", "ka": "ბიბი",
        "pt": "Balanço", "pl": "Huśtawka", "cs": "Houpadlo", "sr": "Лулашка", "kk": "Белбеу"
    },
    "Песочница": {
        "en": "Sandbox", "es": "Caja de Arena", "es-MX": "Caja de Arena",
        "fr": "Bac à Sable", "de": "Sandkasten", "it": "Sabbiera", "tr": "Kum Havuzu",
        "ar": "صندوق الرمل", "he": "ארגז חול", "hy": "Ավազան", "ka": "ქვიშის ყუთი",
        "pt": "Caixa de Areia", "pl": "Piaskownica", "cs": "Pískoviště", "sr": "Песак", "kk": "Құм қорабы"
    },
    
    # ========== НА УЛИЦЕ: В ГОРОДЕ ==========
    "Дом": {
        "en": "House", "es": "Casa", "es-MX": "Casa",
        "fr": "Maison", "de": "Haus", "it": "Casa", "tr": "Ev",
        "ar": "منزل", "he": "בית", "hy": "Տուն", "ka": "სახლი",
        "pt": "Casa", "pl": "Dom", "cs": "Dům", "sr": "Кућа", "kk": "Үй"
    },
    "Улица": {
        "en": "Street", "es": "Calle", "es-MX": "Calle",
        "fr": "Rue", "de": "Straße", "it": "Strada", "tr": "Sokak",
        "ar": "شارع", "he": "רחוב", "hy": "Փողոց", "ka": "ქუჩა",
        "pt": "Rua", "pl": "Ulica", "cs": "Ulice", "sr": "Улица", "kk": "Көше"
    },
    "Дорога": {
        "en": "Road", "es": "Carretera", "es-MX": "Carretera",
        "fr": "Route", "de": "Straße", "it": "Strada", "tr": "Yol",
        "ar": "طريق", "he": "כביש", "hy": "Ճանապարհ", "ka": "გზა",
        "pt": "Estrada", "pl": "Droga", "cs": "Silnice", "sr": "Пут", "kk": "Жол"
    },
    "Светофор": {
        "en": "Traffic Light", "es": "Semáforo", "es-MX": "Semáforo",
        "fr": "Feu de Circulation", "de": "Ampel", "it": "Semaforo", "tr": "Trafik Işığı",
        "ar": "إشارة مرور", "he": "רמזור", "hy": "Լուսակիր", "ka": "შუქნიშანი",
        "pt": "Semáforo", "pl": "Sygnalizacja", "cs": "Světelná Signalizace", "sr": "Семафор", "kk": "Бағдаршам"
    },
    "Зебра": {
        "en": "Zebra Crossing", "es": "Paso de Cebra", "es-MX": "Cebra",
        "fr": "Passage pour Piétons", "de": "Zebrastreifen", "it": "Strisce Pedonali", "tr": "Yaya Geçidi",
        "ar": "ممر مشاة", "he": "מעבר חצייה", "hy": "Հետիոտնային անցում", "ka": "პიეტონული გადასასვლელი",
        "pt": "Faixa de Pedestres", "pl": "Przejście dla Pieszych", "cs": "Přechod pro Chodce", "sr": "Пешачки прелаз", "kk": "Жолаушылар өтуі"
    },
    "Магазин": {
        "en": "Shop", "es": "Tienda", "es-MX": "Tienda",
        "fr": "Magasin", "de": "Laden", "it": "Negozio", "tr": "Mağaza",
        "ar": "متجر", "he": "חנות", "hy": "Խանութ", "ka": "მაღაზია",
        "pt": "Loja", "pl": "Sklep", "cs": "Obchod", "sr": "Prodavnica", "kk": "Дүкен"
    },
    "Парк": {
        "en": "Park", "es": "Parque", "es-MX": "Parque",
        "fr": "Parc", "de": "Park", "it": "Parco", "tr": "Park",
        "ar": "حديقة", "he": "פארק", "hy": "Այգի", "ka": "პარკი",
        "pt": "Parque", "pl": "Park", "cs": "Park", "sr": "Парк", "kk": "Саябақ"
    },
    "Фонтан": {
        "en": "Fountain", "es": "Fuente", "es-MX": "Fuente",
        "fr": "Fontaine", "de": "Brunnen", "it": "Fontana", "tr": "Çeşme",
        "ar": "نافورة", "he": "מזרקה", "hy": "Շատրվան", "ka": "წყლის ფონტანი",
        "pt": "Fonte", "pl": "Fontanna", "cs": "Fontána", "sr": "Фонтана", "kk": "Фонтан"
    },
    "Скамейка": {
        "en": "Bench", "es": "Banco", "es-MX": "Banco",
        "fr": "Banc", "de": "Bank", "it": "Panchina", "tr": "Bank",
        "ar": "مقعد", "he": "ספסל", "hy": "Նստարան", "ka": "სკამი",
        "pt": "Banco", "pl": "Ławka", "cs": "Lavice", "sr": "Клупа", "kk": "Орындық"
    },
    
    # ========== ДОМ И БЫТ: МЕБЕЛЬ ==========
    "Стол": {
        "en": "Table", "es": "Mesa", "es-MX": "Mesa",
        "fr": "Table", "de": "Tisch", "it": "Tavolo", "tr": "Masa",
        "ar": "طاولة", "he": "שולחן", "hy": "Սեղան", "ka": "მაგიდა",
        "pt": "Mesa", "pl": "Stół", "cs": "Stůl", "sr": "Сто", "kk": "Үстел"
    },
    "Стул": {
        "en": "Chair", "es": "Silla", "es-MX": "Silla",
        "fr": "Chaise", "de": "Stuhl", "it": "Sedia", "tr": "Sandalye",
        "ar": "كرسي", "he": "כיסא", "hy": "Աթոռ", "ka": "სკამი",
        "pt": "Cadeira", "pl": "Krzesło", "cs": "Židle", "sr": "Столица", "kk": "Орындық"
    },
    "Кровать": {
        "en": "Bed", "es": "Cama", "es-MX": "Cama",
        "fr": "Lit", "de": "Bett", "it": "Letto", "tr": "Yatak",
        "ar": "سرير", "he": "מיטה", "hy": "Մահճակալ", "ka": "საწოლი",
        "pt": "Cama", "pl": "Łóżko", "cs": "Postel", "sr": "Кревет", "kk": "Төсек"
    },
    "Шкаф": {
        "en": "Wardrobe", "es": "Armario", "es-MX": "Closet",
        "fr": "Armoire", "de": "Schrank", "it": "Armadio", "tr": "Dolap",
        "ar": "خزانة", "he": "ארון", "hy": "Պահարան", "ka": "კარადა",
        "pt": "Guarda-roupa", "pl": "Szafa", "cs": "Skříň", "sr": "Орман", "kk": "Қабырға"
    },
    "Диван": {
        "en": "Sofa", "es": "Sofá", "es-MX": "Sofá",
        "fr": "Canapé", "de": "Sofa", "it": "Divano", "tr": "Kanepe",
        "ar": "أريكة", "he": "ספה", "hy": "Բազմոց", "ka": "დივანი",
        "pt": "Sofá", "pl": "Kanapa", "cs": "Pohovka", "sr": "Кауч", "kk": "Диван"
    },
    "Кресло": {
        "en": "Armchair", "es": "Sillón", "es-MX": "Sillón",
        "fr": "Fauteuil", "de": "Sessel", "it": "Poltrona", "tr": "Koltuk",
        "ar": "كرسي مريح", "he": "כורסה", "hy": "Բազկաթոռ", "ka": "სკამი",
        "pt": "Poltrona", "pl": "Fotel", "cs": "Křeslo", "sr": "Фотеља", "kk": "Жұмсақ орындық"
    },
    "Полка": {
        "en": "Shelf", "es": "Estante", "es-MX": "Estante",
        "fr": "Étagère", "de": "Regal", "it": "Scaffale", "tr": "Raf",
        "ar": "رف", "he": "מדף", "hy": "Դարակ", "ka": "თარო",
        "pt": "Prateleira", "pl": "Półka", "cs": "Polička", "sr": "Полица", "kk": "Сөре"
    },
    "Тумбочка": {
        "en": "Nightstand", "es": "Mesita de Noche", "es-MX": "Nochero",
        "fr": "Table de Chevet", "de": "Nachttisch", "it": "Comodino", "tr": "Komodin",
        "ar": "طاولة جانبية", "he": "שולחן לילה", "hy": "Գիշերային սեղան", "ka": "საძინებლის მაგიდა",
        "pt": "Criado-mudo", "pl": "Szafka Nocna", "cs": "Noční Stolek", "sr": "Ноћни орман", "kk": "Түнгі үстел"
    },
    
    # ========== ДОМ И БЫТ: ИГРУШКИ ==========
    "Мяч": {
        "en": "Ball", "es": "Pelota", "es-MX": "Pelota",
        "fr": "Balle", "de": "Ball", "it": "Palla", "tr": "Top",
        "ar": "كرة", "he": "כדור", "hy": "Գնդակ", "ka": "ბურთი",
        "pt": "Bola", "pl": "Piłka", "cs": "Míč", "sr": "Лопта", "kk": "Доп"
    },
    "Кукла": {
        "en": "Doll", "es": "Muñeca", "es-MX": "Muñeca",
        "fr": "Poupée", "de": "Puppe", "it": "Bambola", "tr": "Bebek",
        "ar": "دمية", "he": "בובה", "hy": "Տիկնիկ", "ka": "თოჯინა",
        "pt": "Boneca", "pl": "Lalka", "cs": "Panenka", "sr": "Лутка", "kk": "Қуыршақ"
    },
    "Машинка": {
        "en": "Toy Car", "es": "Coche de Juguete", "es-MX": "Carrito",
        "fr": "Voiture Jouet", "de": "Spielzeugauto", "it": "Macchinina", "tr": "Oyuncak Araba",
        "ar": "سيارة لعبة", "he": "מכונית צעצוע", "hy": "Խաղալիք մեքենա", "ka": "სათამაშო მანქანა",
        "pt": "Carro de Brinquedo", "pl": "Zabawkowy Samochód", "cs": "Hračkový Vůz", "sr": "Аутомобил играчка", "kk": "Ойыншық машина"
    },
    "Мишка": {
        "en": "Teddy Bear", "es": "Osito de Peluche", "es-MX": "Osito",
        "fr": "Ours en Peluche", "de": "Teddybär", "it": "Orsacchiotto", "tr": "Oyuncak Ayı",
        "ar": "دب محشو", "he": "דובי", "hy": "Փափուկ արջ", "ka": "ტედი",
        "pt": "Ursinho de Pelúcia", "pl": "Miś Pluszowy", "cs": "Medvídek", "sr": "Плушани медвед", "kk": "Тоқыма аю"
    },
    "Пирамидка": {
        "en": "Pyramid", "es": "Pirámide", "es-MX": "Pirámide",
        "fr": "Pyramide", "de": "Pyramide", "it": "Piramide", "tr": "Piramit",
        "ar": "هرم", "he": "פירמידה", "hy": "Պիրամիդ", "ka": "პირამიდა",
        "pt": "Pirâmide", "pl": "Piramida", "cs": "Pyramida", "sr": "Пирамида", "kk": "Пирамида"
    },
    "Конструктор": {
        "en": "Constructor", "es": "Constructor", "es-MX": "Bloques",
        "fr": "Jeu de Construction", "de": "Baukasten", "it": "Costruttore", "tr": "Yapı Seti",
        "ar": "مكعبات بناء", "he": "קונסטרוקטור", "hy": "Կոնստրուկտոր", "ka": "კონსტრუქტორი",
        "pt": "Construtor", "pl": "Klocki", "cs": "Stavebnice", "sr": "Конструктор", "kk": "Конструктор"
    },
    
    # ========== ДОМ И БЫТ: ОДЕЖДА ==========
    "Рубашка": {
        "en": "Shirt", "es": "Camisa", "es-MX": "Camisa",
        "fr": "Chemise", "de": "Hemd", "it": "Camicia", "tr": "Gömlek",
        "ar": "قميص", "he": "חולצה", "hy": "Վերնաշապիկ", "ka": "პერანგი",
        "pt": "Camisa", "pl": "Koszula", "cs": "Košile", "sr": "Кошуља", "kk": "Жейде"
    },
    "Штаны": {
        "en": "Pants", "es": "Pantalones", "es-MX": "Pantalones",
        "fr": "Pantalon", "de": "Hose", "it": "Pantaloni", "tr": "Pantolon",
        "ar": "بنطلون", "he": "מכנסיים", "hy": "Տաբատ", "ka": "შარვალი",
        "pt": "Calças", "pl": "Spodnie", "cs": "Kalhoty", "sr": "Панталоне", "kk": "Шалбар"
    },
    "Платье": {
        "en": "Dress", "es": "Vestido", "es-MX": "Vestido",
        "fr": "Robe", "de": "Kleid", "it": "Vestito", "tr": "Elbise",
        "ar": "فستان", "he": "שמלה", "hy": "Պատմուճան", "ka": "კაბა",
        "pt": "Vestido", "pl": "Sukienka", "cs": "Šaty", "sr": "Хаљина", "kk": "Көйлек"
    },
    "Юбка": {
        "en": "Skirt", "es": "Falda", "es-MX": "Falda",
        "fr": "Jupe", "de": "Rock", "it": "Gonna", "tr": "Etek",
        "ar": "تنورة", "he": "חצאית", "hy": "Զգեստ", "ka": "ქვედაბოლო",
        "pt": "Saia", "pl": "Spódnica", "cs": "Sukně", "sr": "Сукња", "kk": "Юбка"
    },
    "Куртка": {
        "en": "Jacket", "es": "Chaqueta", "es-MX": "Chamarra",
        "fr": "Veste", "de": "Jacke", "it": "Giacca", "tr": "Ceket",
        "ar": "سترة", "he": "ז'קט", "hy": "Կուրտկա", "ka": "ქურთუკი",
        "pt": "Jaqueta", "pl": "Kurtka", "cs": "Bunda", "sr": "Јакна", "kk": "Куртка"
    },
    "Пальто": {
        "en": "Coat", "es": "Abrigo", "es-MX": "Abrigo",
        "fr": "Manteau", "de": "Mantel", "it": "Cappotto", "tr": "Palto",
        "ar": "معطف", "he": "מעיל", "hy": "Պալտո", "ka": "პალტო",
        "pt": "Casaco", "pl": "Płaszcz", "cs": "Kabát", "sr": "Капут", "kk": "Пальто"
    },
    "Шапка": {
        "en": "Hat", "es": "Gorro", "es-MX": "Gorra",
        "fr": "Chapeau", "de": "Mütze", "it": "Cappello", "tr": "Şapka",
        "ar": "قبعة", "he": "כובע", "hy": "Վերարկու", "ka": "ქუდი",
        "pt": "Chapéu", "pl": "Czapka", "cs": "Čepice", "sr": "Капа", "kk": "Бас киім"
    },
    "Шарф": {
        "en": "Scarf", "es": "Bufanda", "es-MX": "Bufanda",
        "fr": "Écharpe", "de": "Schal", "it": "Sciarpa", "tr": "Atkı",
        "ar": "وشاح", "he": "צעיף", "hy": "Շարֆ", "ka": "შარფი",
        "pt": "Lenço", "pl": "Szalik", "cs": "Šála", "sr": "Шал", "kk": "Шарф"
    },
    "Перчатки": {
        "en": "Gloves", "es": "Guantes", "es-MX": "Guantes",
        "fr": "Gants", "de": "Handschuhe", "it": "Guanti", "tr": "Eldiven",
        "ar": "قفازات", "he": "כפפות", "hy": "Ձեռնոցներ", "ka": "თხილამურები",
        "pt": "Luvas", "pl": "Rękawiczki", "cs": "Rukavice", "sr": "Рукавице", "kk": "Қолғап"
    },
    
    # ========== ДОМ И БЫТ: ОБУВЬ ==========
    "Туфли": {
        "en": "Shoes", "es": "Zapatos", "es-MX": "Zapatos",
        "fr": "Chaussures", "de": "Schuhe", "it": "Scarpe", "tr": "Ayakkabı",
        "ar": "أحذية", "he": "נעליים", "hy": "Կոշիկներ", "ka": "ფეხსაცმელი",
        "pt": "Sapatos", "pl": "Buty", "cs": "Boty", "sr": "Ципеле", "kk": "Аяқ киім"
    },
    "Ботинки": {
        "en": "Boots", "es": "Botas", "es-MX": "Botas",
        "fr": "Bottes", "de": "Stiefel", "it": "Stivali", "tr": "Bot",
        "ar": "أحذية طويلة", "he": "מגפיים", "hy": "Ճտքակոշիկներ", "ka": "ჩექმები",
        "pt": "Botas", "pl": "Buty", "cs": "Boty", "sr": "Чизме", "kk": "Ботинок"
    },
    "Кроссовки": {
        "en": "Sneakers", "es": "Zapatillas", "es-MX": "Tenis",
        "fr": "Baskets", "de": "Turnschuhe", "it": "Scarpe da Ginnastica", "tr": "Spor Ayakkabı",
        "ar": "حذاء رياضي", "he": "נעלי ספורט", "hy": "Սպորտային կոշիկներ", "ka": "სპორტული ფეხსაცმელი",
        "pt": "Tênis", "pl": "Trampki", "cs": "Teniskу", "sr": "Патике", "kk": "Спорттық аяқ киім"
    },
    "Сандалии": {
        "en": "Sandals", "es": "Sandalias", "es-MX": "Sandalias",
        "fr": "Sandales", "de": "Sandalen", "it": "Sandali", "tr": "Sandalet",
        "ar": "صنادل", "he": "סנדלים", "hy": "Սանդալներ", "ka": "სანდალები",
        "pt": "Sandálias", "pl": "Sandały", "cs": "Sandály", "sr": "Сандале", "kk": "Сандалдар"
    },
    "Тапочки": {
        "en": "Slippers", "es": "Zapatillas", "es-MX": "Pantunflas",
        "fr": "Pantoufles", "de": "Hausschuhe", "it": "Pantofole", "tr": "Terlik",
        "ar": "شبشب", "he": "נעלי בית", "hy": "Տնային կոշիկներ", "ka": "ჭაობები",
        "pt": "Chinelos", "pl": "Kapcie", "cs": "Pantofle", "sr": "Папуче", "kk": "Үй тапсымасы"
    },
    "Сапоги": {
        "en": "Boots", "es": "Botas", "es-MX": "Botas",
        "fr": "Bottes", "de": "Stiefel", "it": "Stivali", "tr": "Çizme",
        "ar": "جزمة", "he": "מגפיים", "hy": "Ճտքակոշիկներ", "ka": "ჩექმები",
        "pt": "Botas", "pl": "Buty", "cs": "Boty", "sr": "Чизме", "kk": "Етік"
    },
    
    # ========== ДОМ И БЫТ: ИНСТРУМЕНТЫ ==========
    "Молоток": {
        "en": "Hammer", "es": "Martillo", "es-MX": "Martillo",
        "fr": "Marteau", "de": "Hammer", "it": "Martello", "tr": "Çekiç",
        "ar": "مطرقة", "he": "פטיש", "hy": "Մուրճ", "ka": "ჩაქუჩი",
        "pt": "Martelo", "pl": "Młotek", "cs": "Kladivo", "sr": "Чекић", "kk": "Балға"
    },
    "Отвертка": {
        "en": "Screwdriver", "es": "Destornillador", "es-MX": "Desarmador",
        "fr": "Tournevis", "de": "Schraubendreher", "it": "Cacciavite", "tr": "Tornavida",
        "ar": "مفك براغي", "he": "מברג", "hy": "Պտուտակահան", "ka": "საბურღი",
        "pt": "Chave de Fenda", "pl": "Śrubokręt", "cs": "Šroubovák", "sr": "Одвијач", "kk": "Бұрағыш"
    },
    "Пила": {
        "en": "Saw", "es": "Sierra", "es-MX": "Sierra",
        "fr": "Scie", "de": "Säge", "it": "Sega", "tr": " testere",
        "ar": "منشار", "he": "מסור", "hy": "Սղոց", "ka": "ხერხი",
        "pt": "Serra", "pl": "Piła", "cs": "Pila", "sr": "Тестера", "kk": "Ара"
    },
    "Дрель": {
        "en": "Drill", "es": "Taladro", "es-MX": "Taladro",
        "fr": "Perceuse", "de": "Bohrer", "it": "Trapano", "tr": "Matkap",
        "ar": "مثقاب", "he": "מקדחה", "hy": "Հորատ", "ka": "ბურღი",
        "pt": "Furadeira", "pl": "Wiertarka", "cs": "Vrták", "sr": "Бушилица", "kk": "Бұрғы"
    },
    "Гвозди": {
        "en": "Nails", "es": "Clavos", "es-MX": "Clavos",
        "fr": "Clous", "de": "Nägel", "it": "Chiodi", "tr": "Çiviler",
        "ar": "مسامير", "he": "מסמרים", "hy": "Մեխեր", "ka": "ლურსმნები",
        "pt": "Pregos", "pl": "Gwoździe", "cs": "Hřebíky", "sr": "Ексер", "kk": "Шаңбақ"
    },
    "Шурупы": {
        "en": "Screws", "es": "Tornillos", "es-MX": "Tornillos",
        "fr": "Vis", "de": "Schrauben", "it": "Viti", "tr": "Vidalar",
        "ar": "براغي", "he": "ברגים", "hy": "Պտուտակներ", "ka": "ხრახნები",
        "pt": "Parafusos", "pl": "Śruby", "cs": "Šrouby", "sr": "Вијци", "kk": "Бұрандалар"
    },
    "Ключ": {
        "en": "Key", "es": "Llave", "es-MX": "Llave",
        "fr": "Clé", "de": "Schlüssel", "it": "Chiave", "tr": "Anahtar",
        "ar": "مفتاح", "he": "מפתח", "hy": "Բանալի", "ka": "გასაღები",
        "pt": "Chave", "pl": "Klucz", "cs": "Klíč", "sr": "Кључ", "kk": "Кілт"
    },
    
    # ========== ДОМ И БЫТ: ПОСУДА ==========
    "Тарелка": {
        "en": "Plate", "es": "Plato", "es-MX": "Plato",
        "fr": "Assiette", "de": "Teller", "it": "Piatto", "tr": "Tabak",
        "ar": "طبق", "he": "צלחת", "hy": "Ափսե", "ka": "თეფში",
        "pt": "Prato", "pl": "Talerz", "cs": "Talíř", "sr": "Тањир", "kk": "Табақ"
    },
    "Чашка": {
        "en": "Cup", "es": "Taza", "es-MX": "Taza",
        "fr": "Tasse", "de": "Tasse", "it": "Tazza", "tr": "Fincan",
        "ar": "كوب", "he": "כוס", "hy": "Բաժակ", "ka": "ჭიქა",
        "pt": "Xícara", "pl": "Kubek", "cs": "Šálek", "sr": "Шоља", "kk": "Шыны"
    },
    "Ложка": {
        "en": "Spoon", "es": "Cuchara", "es-MX": "Cuchara",
        "fr": "Cuillère", "de": "Löffel", "it": "Cucchiaio", "tr": "Kaşık",
        "ar": "ملعقة", "he": "כפית", "hy": "Պատառաք", "ka": "კოვზი",
        "pt": "Colher", "pl": "Łyżka", "cs": "Lžíce", "sr": "Кашика", "kk": "Қасық"
    },
    "Вилка": {
        "en": "Fork", "es": "Tenedor", "es-MX": "Tenedor",
        "fr": "Fourchette", "de": "Gabel", "it": "Forchetta", "tr": "Çatal",
        "ar": "شوكة", "he": "מזלג", "hy": "Պատառաք", "ka": "ჩანგალი",
        "pt": "Garfo", "pl": "Widelec", "cs": "Vidlička", "sr": "Вилјушка", "kk": "Шанышқы"
    },
    "Нож": {
        "en": "Knife", "es": "Cuchillo", "es-MX": "Cuchillo",
        "fr": "Couteau", "de": "Messer", "it": "Coltello", "tr": "Bıçak",
        "ar": "سكين", "he": "סכין", "hy": "Դանակ", "ka": "დანა",
        "pt": "Faca", "pl": "Nóż", "cs": "Nůž", "sr": "Нож", "kk": "Пышақ"
    },
    "Кастрюля": {
        "en": "Pot", "es": "Olla", "es-MX": "Olla",
        "fr": "Casserole", "de": "Topf", "it": "Pentola", "tr": "Tencere",
        "ar": "وعاء", "he": "סיר", "hy": "Պան", "ka": "ქვაბი",
        "pt": "Panela", "pl": "Garnuszek", "cs": "Hrnec", "sr": "Шерпа", "kk": "Кастрюля"
    },
    "Сковорода": {
        "en": "Pan", "es": "Sartén", "es-MX": "Sartén",
        "fr": "Poêle", "de": "Pfanne", "it": "Padella", "tr": "Tava",
        "ar": "مقلاة", "he": "מחבת", "hy": "Տապակ", "ka": "პანი",
        "pt": "Frigideira", "pl": "Patelnia", "cs": "Pánev", "sr": "Тигањ", "kk": "Таба"
    },
    "Чайник": {
        "en": "Kettle", "es": "Tetera", "es-MX": "Hervidor",
        "fr": "Bouilloire", "de": "Wasserkocher", "it": "Bollitore", "tr": "Su Bardağı",
        "ar": "غلاية", "he": "קומקום", "hy": "Սամովար", "ka": "ჩაიდანი",
        "pt": "Chaleira", "pl": "Czajnik", "cs": "Konvice", "sr": "Чайник", "kk": "Шайнек"
    },
    
    # ========== ДОМ И БЫТ: ПРИБОРЫ ==========
    "Холодильник": {
        "en": "Refrigerator", "es": "Refrigerador", "es-MX": "Refrigerador",
        "fr": "Réfrigérateur", "de": "Kühlschrank", "it": "Frigorifero", "tr": "Buzdolabı",
        "ar": "ثلاجة", "he": "מקרר", "hy": "Սառնարան", "ka": "მაცივარი",
        "pt": "Geladeira", "pl": "Lodówka", "cs": "Lednička", "sr": "Фрижидер", "kk": "Тоңазытқыш"
    },
    "Плита": {
        "en": "Stove", "es": "Estufa", "es-MX": "Estufa",
        "fr": "Cuisinière", "de": "Herd", "it": "Fornello", "tr": "Ocak",
        "ar": "موقد", "he": "כיריים", "hy": "Վառարան", "ka": "ღუმელი",
        "pt": "Fogão", "pl": "Kuchenka", "cs": "Sporák", "sr": "Шпорет", "kk": "Пеш"
    },
    "Стиральная машина": {
        "en": "Washing Machine", "es": "Lavadora", "es-MX": "Lavadora",
        "fr": "Lave-Linge", "de": "Waschmaschine", "it": "Lavatrice", "tr": "Çamaşır Makinesi",
        "ar": "غسالة", "he": "מכונת כביסה", "hy": "Լվացքի մեքենա", "ka": "სარეცხი მანქანა",
        "pt": "Máquina de Lavar", "pl": "Pralka", "cs": "Pračka", "sr": "Веш машина", "kk": "Кір жуғыш машина"
    },
    "Пылесос": {
        "en": "Vacuum Cleaner", "es": "Aspiradora", "es-MX": "Aspiradora",
        "fr": "Aspirateur", "de": "Staubsauger", "it": "Aspirapolvere", "tr": "Elektrikli Süpürge",
        "ar": "مكنسة كهربائية", "he": "שואב אבק", "hy": "Փոշեկուլ", "ka": "წმენდავი",
        "pt": "Aspirador", "pl": "Odkurzacz", "cs": "Vysavač", "sr": "Аспиратор", "kk": "Тозаң сорғыш"
    },
    "Микроволновка": {
        "en": "Microwave", "es": "Microondas", "es-MX": "Microondas",
        "fr": "Micro-Ondes", "de": "Mikrowelle", "it": "Forno a Microonde", "tr": "Mikrodalga",
        "ar": "ميكروويف", "he": "מיקרוגל", "hy": "Միկրոալիքային", "ka": "მიკროტალღური",
        "pt": "Microondas", "pl": "Mikrofalówka", "cs": "Mikrovlnná Trouba", "sr": "Микроталасна", "kk": "Микротолқынды"
    },
    "Утюг": {
        "en": "Iron", "es": "Plancha", "es-MX": "Plancha",
        "fr": "Fer à Repasser", "de": "Bügeleisen", "it": "Ferro da Stiro", "tr": "Ütü",
        "ar": "مكواة", "he": "מגהץ", "hy": "Արդուկ", "ka": "ვარგისი",
        "pt": "Ferro de Passar", "pl": "Żelazko", "cs": "Žehlička", "sr": "Пегла", "kk": "Үтік"
    },
    
    # ========== ДОМ И БЫТ: РАЗНОЕ ==========
    "Телевизор": {
        "en": "TV", "es": "Televisor", "es-MX": "Televisión",
        "fr": "Télévision", "de": "Fernseher", "it": "Televisore", "tr": "Televizyon",
        "ar": "تلفزيون", "he": "טלוויזיה", "hy": "Հեռուստացույց", "ka": "ტელევიზორი",
        "pt": "Televisão", "pl": "Telewizor", "cs": "Televize", "sr": "Телевизор", "kk": "Теледидар"
    },
    "Телефон": {
        "en": "Phone", "es": "Teléfono", "es-MX": "Teléfono",
        "fr": "Téléphone", "de": "Telefon", "it": "Telefono", "tr": "Telefon",
        "ar": "هاتف", "he": "טלפון", "hy": "Հեռախոս", "ka": "ტელეფონი",
        "pt": "Telefone", "pl": "Telefon", "cs": "Telefon", "sr": "Телефон", "kk": "Телефон"
    },
    "Часы": {
        "en": "Clock", "es": "Reloj", "es-MX": "Reloj",
        "fr": "Horloge", "de": "Uhr", "it": "Orologio", "tr": "Saat",
        "ar": "ساعة", "he": "שעון", "hy": "Ժամացույց", "ka": "საათი",
        "pt": "Relógio", "pl": "Zegar", "cs": "Hodiny", "sr": "Сат", "kk": "Сағат"
    },
    "Зеркало": {
        "en": "Mirror", "es": "Espejo", "es-MX": "Espejo",
        "fr": "Miroir", "de": "Spiegel", "it": "Specchio", "tr": "Ayna",
        "ar": "مرآة", "he": "מראה", "hy": "Հայելի", "ka": "სარკე",
        "pt": "Espelho", "pl": "Lustro", "cs": "Zrcadlo", "sr": "Огледало", "kk": "Айна"
    },
    "Книга": {
        "en": "Book", "es": "Libro", "es-MX": "Libro",
        "fr": "Livre", "de": "Buch", "it": "Libro", "tr": "Kitap",
        "ar": "كتاب", "he": "ספר", "hy": "Գիրք", "ka": "წიგნი",
        "pt": "Livro", "pl": "Książka", "cs": "Kniha", "sr": "Књига", "kk": "Кітап"
    },
    "Настольная игра": {
        "en": "Board Game", "es": "Juego de Mesa", "es-MX": "Juego de Mesa",
        "fr": "Jeu de Société", "de": "Brettspiel", "it": "Gioco da Tavolo", "tr": "Masa Oyunu",
        "ar": "لعبة لوحية", "he": "משחק קופסה", "hy": "Սեղանի խաղ", "ka": "საბანო თამაში",
        "pt": "Jogo de Tabuleiro", "pl": "Gra Planszowa", "cs": "Desková Hra", "sr": "Друштвена игра", "kk": "Настолдық ойын"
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
        # print(f"Нет перевода для '{russian_word}', используем русский")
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

