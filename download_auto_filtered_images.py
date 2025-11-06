import os
import re
import requests
from urllib.parse import quote
import time

# 🔑 Pixabay API key
API_KEY = "53095485-a1b4901e48520f2223618ac37"

# 📄 Путь к MD файлу с таблицей карточек
MD_FILE = "ТАБЛИЦА_ВСЕХ_КАРТОЧЕК.md"

# 📁 Папка, куда будут сохраняться изображения
BASE_DIR = "images"

# Категория для фильтрации (None = все категории)
FILTER_CATEGORY = "Медицина"  # Изменить на None для всех категорий

# Словарь переводов для улучшения поиска
TRANSLATIONS = {
    "Бинт": "medical bandage",
    "Больница": "hospital building",
    "Кабинет": "doctor office",
    "Рентген": "x-ray medical",
    "Стетоскоп": "stethoscope medical",
    "Таблетки": "medicine pills",
    "Термометр": "medical thermometer",
    "Шприц": "medical syringe",
    "ЛОР": "ear nose throat doctor",
    "Окулист": "eye doctor ophthalmologist",
    "Педиатр": "pediatrician doctor",
    "Стоматолог": "dentist doctor",
    "Терапевт": "general practitioner doctor",
    "Хирург": "surgeon doctor",
    "Глаз": "human eye",
    "Голова": "human head",
    "Живот": "human stomach abdomen",
    "Колено": "human knee",
    "Локоть": "human elbow",
    "Нога": "human leg",
    "Нос": "human nose",
    "Палец": "human finger",
    "Плечо": "human shoulder",
    "Рот": "human mouth",
    "Рука": "human hand",
    "Спина": "human back",
    "Ухо": "human ear",
}

def translate_query(query):
    """Переводит запрос на английский для лучшего поиска"""
    return TRANSLATIONS.get(query, query)

def parse_markdown_table(md_file, filter_category=None):
    """Парсит MD таблицу и извлекает названия карточек и пути к файлам"""
    cards = []
    current_category = None
    
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Пропускаем заголовки и ищем строки таблицы
    for line in lines:
        # Пропускаем заголовки, пустые строки и разделители
        if line.startswith('|') and '№' not in line and '---' not in line:
            # Разбиваем строку по |
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 5:
                # parts[0] - пустой, parts[1] - №, parts[2] - Категория, 
                # parts[3] - Подкатегория, parts[4] - Название, parts[5] - Файл
                category = parts[2].strip()
                name = parts[4].strip()
                file_path = parts[5].strip()
                
                # Определяем категорию (если не пустая)
                if category:
                    current_category = category
                
                # Убираем обратные кавычки из пути
                file_path = file_path.replace('`', '').strip()
                
                if name and file_path:
                    # Фильтруем по категории, если указана
                    if filter_category is None or current_category == filter_category:
                        cards.append({
                            'name': name,
                            'file_path': file_path,
                            'category': current_category or 'Неизвестно'
                        })
    
    return cards

def get_base_filename(filepath):
    """Извлекает базовое имя файла без расширения и папки"""
    # Убираем префикс images/ если есть
    if filepath.startswith('images/'):
        filepath = filepath[7:]
    
    # Получаем имя файла с расширением
    filename = os.path.basename(filepath)
    # Убираем расширение
    base_name = os.path.splitext(filename)[0]
    
    # Получаем директорию
    directory = os.path.dirname(filepath)
    if directory.startswith('images/'):
        directory = directory[7:]
    
    return base_name, directory

def score_image(hit, search_query):
    """
    Оценивает качество изображения для детских карточек.
    Возвращает оценку от 0 до 100.
    """
    score = 30  # Базовая оценка (ниже, чтобы важнее были релевантность)
    
    tags = hit.get("tags", "").lower()
    search_words = search_query.lower().split()
    
    # КРИТИЧНО: Проверка релевантности - изображение должно содержать ключевые слова из запроса
    relevance_bonus = 0
    for word in search_words:
        if word in tags:
            relevance_bonus += 10
    
    # Если нет релевантности, сильно снижаем оценку
    if relevance_bonus == 0:
        score -= 20  # Штраф за нерелевантность
    
    score += relevance_bonus
    
    # Популярность (но меньше вес, чем релевантность)
    likes = hit.get("likes", 0)
    downloads = hit.get("downloads", 0)
    
    if likes > 0:
        score += min(10, likes / 100)
    if downloads > 0:
        score += min(5, downloads / 1000)
    
    # Проверяем соотношение сторон (квадратные лучше)
    width = hit.get("imageWidth", 0)
    height = hit.get("imageHeight", 0)
    if width > 0 and height > 0:
        ratio = width / height
        # Если соотношение близко к 1:1 (от 0.9 до 1.1) - бонус
        if 0.9 <= ratio <= 1.1:
            score += 10
        elif 0.8 <= ratio <= 1.2:
            score += 5
        elif 0.7 <= ratio <= 1.3:
            score += 2
    
    # Проверяем теги на качество изображения
    if tags:
        if "isolated" in tags:
            score += 15
        if "white" in tags and "background" in tags:
            score += 15
        elif "white" in tags or "background" in tags:
            score += 8
        if "studio" in tags:
            score += 10
        if "medical" in tags or "medicine" in tags:
            score += 12
        if "object" in tags or "item" in tags:
            score += 5
    
    # Проверяем тип изображения (photo лучше, чем vector для фотографий)
    image_type = hit.get("type", "")
    if image_type == "photo":
        score += 5
    
    return score

def search_best_image(query, api_key, max_attempts=4):
    """
    Ищет лучшее изображение, пробуя разные поисковые запросы.
    Возвращает лучшее изображение или None.
    """
    # Переводим запрос на английский
    english_query = translate_query(query)
    
    # Более точные поисковые запросы с приоритетом на изолированные объекты
    search_queries = [
        f"{english_query} isolated white background",  # Самый специфичный
        f"{english_query} isolated",                   # Изолированный
        f"{english_query} on white background",        # На белом фоне
        f"{english_query} white background",           # Без isolated
        english_query,                                  # Простой запрос
    ]
    
    best_image = None
    best_score = 0
    all_candidates = []
    
    for search_query in search_queries[:max_attempts]:
        try:
            url = f"https://pixabay.com/api/?key={api_key}&q={quote(search_query)}&image_type=photo&per_page=50&safesearch=true"
            
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            if not data.get("hits"):
                continue
            
            print(f"   Найдено результатов для '{search_query}': {len(data.get('hits', []))}")
            
            # Оцениваем каждое изображение
            for hit in data["hits"]:
                # Проверяем соотношение сторон (примерно квадратное)
                width = hit.get("imageWidth", 0)
                height = hit.get("imageHeight", 0)
                if width > 0 and height > 0:
                    ratio = width / height
                    # Фильтруем только квадратные или близкие к квадрату
                    if 0.7 <= ratio <= 1.3:
                        score = score_image(hit, search_query)
                        all_candidates.append((hit, score, search_query))
                        if score > best_score:
                            best_score = score
                            best_image = hit
            
            # Если нашли хорошее изображение (score > 70), используем его
            if best_score > 70:
                break
            
            # Небольшая задержка между запросами
            time.sleep(0.3)
            
        except Exception as e:
            print(f"   Ошибка при поиске '{search_query}': {e}")
            continue
    
    # Если не нашли хорошее, выбираем лучшее из всех кандидатов
    if all_candidates and not best_image:
        all_candidates.sort(key=lambda x: x[1], reverse=True)
        if all_candidates:
            best_image = all_candidates[0][0]
            best_score = all_candidates[0][1]
            print(f"   Выбрано лучшее из {len(all_candidates)} кандидатов")
    
    return best_image

def download_image(query, filepath, api_key):
    """Скачивает лучшее изображение с Pixabay по запросу"""
    # Убираем префикс images/ из пути, если он есть
    if filepath.startswith('images/'):
        filepath = filepath[7:]
    
    base_name, directory = get_base_filename(filepath)
    
    # Получаем расширение исходного файла
    original_ext = os.path.splitext(filepath)[1] or '.png'
    
    # Пропуск, если уже скачано
    full_path = os.path.join(BASE_DIR, filepath)
    if os.path.exists(full_path):
        print(f"[SKIP] Уже скачано: {full_path}")
        return True
    
    # Создаём папки
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    
    print(f"   Ищу лучшее изображение для '{query}'...")
    
    # Ищем лучшее изображение
    best_image = search_best_image(query, api_key)
    
    if not best_image:
        print(f"   Не найдено подходящих изображений для: {query}")
        return False
    
    try:
        # Используем webformatURL (обычно хорошего качества) или largeImageURL
        img_url = best_image.get("webformatURL") or best_image.get("largeImageURL")
        
        if not img_url:
            print(f"   Нет URL для изображения: {query}")
            return False
        
        # Показываем оценку и теги
        score = score_image(best_image, translate_query(query))
        tags = best_image.get("tags", "нет тегов")
        width = best_image.get("imageWidth", 0)
        height = best_image.get("imageHeight", 0)
        ratio = f"{width}x{height}" if width > 0 and height > 0 else "неизвестно"
        
        # Показываем релевантность
        search_words = translate_query(query).lower().split()
        relevant_tags = [tag for tag in tags.lower().split(", ") if any(word in tag for word in search_words)]
        relevance = "[OK] Релевантно" if relevant_tags else "[!] Может быть нерелевантно"
        
        print(f"   Оценка: {score:.0f}/100, размер: {ratio}")
        print(f"   Теги: {tags[:80]}")
        print(f"   {relevance}")
        
        # Скачиваем изображение
        img_response = requests.get(img_url)
        img_response.raise_for_status()
        img_data = img_response.content
        
        # Сохраняем
        with open(full_path, "wb") as f_out:
            f_out.write(img_data)
        
        print(f"   Сохранено: {full_path}")
        return True
        
    except Exception as e:
        print(f"   Ошибка при скачивании '{query}': {e}")
        return False

def main():
    import sys
    import io
    
    # Исправляем кодировку для Windows
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("Начинаю парсинг таблицы карточек...")
    cards = parse_markdown_table(MD_FILE, FILTER_CATEGORY)
    
    if FILTER_CATEGORY:
        print(f"Найдено карточек в категории '{FILTER_CATEGORY}': {len(cards)}")
    else:
        print(f"Найдено карточек: {len(cards)}")
    
    if not cards:
        print("Карточки не найдены!")
        return
    
    print(f"\nНачинаю скачивание изображений с автоматическим выбором лучших...")
    print(f"Фильтры: изолированные объекты на белом фоне, квадратные изображения\n")
    
    success_count = 0
    skip_count = 0
    error_count = 0
    
    for i, card in enumerate(cards, 1):
        print(f"[{i}/{len(cards)}] Обрабатываю: {card['name']} ({card['category']})")
        result = download_image(card['name'], card['file_path'], API_KEY)
        
        if result:
            if os.path.exists(os.path.join(BASE_DIR, card['file_path'].replace('images/', ''))):
                success_count += 1
            else:
                skip_count += 1
        else:
            error_count += 1
        
        # Небольшая задержка между карточками
        if i < len(cards):
            time.sleep(0.5)
    
    print(f"\nГотово!")
    print(f"Статистика:")
    print(f"   Скачано: {success_count}")
    print(f"   Пропущено (уже были): {skip_count}")
    print(f"   Ошибок: {error_count}")
    print(f"\nВсе изображения автоматически отфильтрованы для лучшего качества!")
    print(f"Изображения оптимизированы: изолированные объекты на белом фоне")

if __name__ == "__main__":
    main()
