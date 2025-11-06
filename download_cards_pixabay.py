import os
import re
import requests
from urllib.parse import quote

# 🔑 Pixabay API key
API_KEY = "53095485-a1b4901e48520f2223618ac37"

# 📄 Путь к MD файлу с таблицей карточек
MD_FILE = "ТАБЛИЦА_ВСЕХ_КАРТОЧЕК.md"

# 📁 Папка, куда будут сохраняться изображения
BASE_DIR = "images"

def parse_markdown_table(md_file):
    """Парсит MD таблицу и извлекает названия карточек и пути к файлам"""
    cards = []
    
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
                name = parts[4].strip()
                file_path = parts[5].strip()
                
                # Убираем обратные кавычки из пути
                file_path = file_path.replace('`', '').strip()
                
                if name and file_path:
                    cards.append({
                        'name': name,
                        'file_path': file_path
                    })
    
    return cards

def download_image(query, filepath, api_key):
    """Скачивает изображение с Pixabay по запросу"""
    # Убираем префикс images/ из пути, если он есть
    if filepath.startswith('images/'):
        filepath = filepath[7:]  # Убираем 'images/'
    
    # Пропуск, если уже скачано
    full_path = os.path.join(BASE_DIR, filepath)
    if os.path.exists(full_path):
        print(f"✅ Уже скачано: {full_path}")
        return True
    
    # Создаём папки
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    
    # Запрос к Pixabay с улучшенными параметрами для изолированных объектов
    # Добавляем ключевые слова для поиска изолированных объектов на белом фоне
    search_query = f"{query} isolated white background studio"
    url = f"https://pixabay.com/api/?key={api_key}&q={quote(search_query)}&image_type=photo&per_page=5&safesearch=true"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("hits"):
            print(f"⚠️ Не найдено изображений для: {query}")
            return False
        
        # Ищем квадратное изображение (примерно 1:1 соотношение)
        # Используем webformatURL с размером, или largeImageURL
        best_image = None
        for hit in data["hits"]:
            # Проверяем соотношение сторон (примерно квадратное)
            width = hit.get("imageWidth", 0)
            height = hit.get("imageHeight", 0)
            if width > 0 and height > 0:
                ratio = width / height
                # Если соотношение близко к 1:1 (от 0.8 до 1.2)
                if 0.8 <= ratio <= 1.2:
                    best_image = hit
                    break
        
        # Если не нашли квадратное, берем первое
        if not best_image:
            best_image = data["hits"][0]
        
        # Используем webformatURL (обычно хорошего качества) или largeImageURL
        img_url = best_image.get("webformatURL") or best_image.get("largeImageURL")
        
        if not img_url:
            print(f"⚠️ Нет URL для изображения: {query}")
            return False
        
        # Скачиваем изображение
        img_response = requests.get(img_url)
        img_response.raise_for_status()
        img_data = img_response.content
        
        # Сохраняем
        with open(full_path, "wb") as f_out:
            f_out.write(img_data)
        
        print(f"💾 Сохранено: {full_path}")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка при обработке '{query}': {e}")
        return False

def main():
    print("🚀 Начинаю парсинг таблицы карточек...")
    cards = parse_markdown_table(MD_FILE)
    print(f"📋 Найдено карточек: {len(cards)}")
    
    print("\n📥 Начинаю скачивание изображений...\n")
    
    success_count = 0
    skip_count = 0
    error_count = 0
    
    for i, card in enumerate(cards, 1):
        print(f"[{i}/{len(cards)}] Обрабатываю: {card['name']}")
        result = download_image(card['name'], card['file_path'], API_KEY)
        
        if result:
            if os.path.exists(os.path.join(BASE_DIR, card['file_path'])):
                success_count += 1
            else:
                skip_count += 1
        else:
            error_count += 1
    
    print(f"\n✅ Готово!")
    print(f"📊 Статистика:")
    print(f"   💾 Скачано: {success_count}")
    print(f"   ⏭️  Пропущено (уже были): {skip_count}")
    print(f"   ❌ Ошибок: {error_count}")

if __name__ == "__main__":
    main()

