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

# Количество вариантов для каждой карточки (5 вариантов: 2, 3, 4, 5, 6)
VARIANTS_COUNT = 5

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

def download_image_variants(query, filepath, api_key, variants_count):
    """Скачивает несколько вариантов изображения с Pixabay"""
    # Убираем префикс images/ из пути, если он есть
    if filepath.startswith('images/'):
        filepath = filepath[7:]
    
    base_name, directory = get_base_filename(filepath)
    
    # Получаем расширение исходного файла
    original_ext = os.path.splitext(filepath)[1] or '.png'
    
    # Создаём папки
    target_dir = os.path.join(BASE_DIR, directory) if directory else BASE_DIR
    os.makedirs(target_dir, exist_ok=True)
    
    # Запрос к Pixabay с улучшенными параметрами для изолированных объектов
    # Добавляем ключевые слова для поиска изолированных объектов на белом фоне
    search_query = f"{query} isolated white background studio"
    url = f"https://pixabay.com/api/?key={api_key}&q={quote(search_query)}&image_type=photo&per_page={variants_count * 3}&safesearch=true"
    
    downloaded = 0
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("hits"):
            print(f"⚠️ Не найдено изображений для: {query}")
            return 0
        
        # Фильтруем квадратные изображения (примерно 1:1 соотношение)
        square_images = []
        for hit in data["hits"]:
            width = hit.get("imageWidth", 0)
            height = hit.get("imageHeight", 0)
            if width > 0 and height > 0:
                ratio = width / height
                # Если соотношение близко к 1:1 (от 0.8 до 1.2)
                if 0.8 <= ratio <= 1.2:
                    square_images.append(hit)
                    if len(square_images) >= variants_count:
                        break
        
        # Если не нашли достаточно квадратных, берем любые
        if len(square_images) < variants_count:
            square_images = data["hits"][:variants_count]
        
        # Скачиваем варианты (2, 3, 4, 5, 6)
        for i, hit in enumerate(square_images[:variants_count], start=2):
            variant_filename = f"{base_name}{i}{original_ext}"
            variant_path = os.path.join(target_dir, variant_filename)
            
            # Пропуск, если уже скачано
            if os.path.exists(variant_path):
                print(f"✅ Уже скачано: {variant_path}")
                downloaded += 1
                continue
            
            # Используем webformatURL (обычно хорошего качества) или largeImageURL
            img_url = hit.get("webformatURL") or hit.get("largeImageURL")
            
            if not img_url:
                print(f"⚠️ Нет URL для изображения {i}: {query}")
                continue
            
            # Скачиваем изображение
            try:
                img_response = requests.get(img_url)
                img_response.raise_for_status()
                img_data = img_response.content
                
                # Сохраняем
                with open(variant_path, "wb") as f_out:
                    f_out.write(img_data)
                
                print(f"💾 Сохранено: {variant_path}")
                downloaded += 1
                
            except Exception as e:
                print(f"❌ Ошибка при скачивании варианта {i} для '{query}': {e}")
        
        return downloaded
        
    except Exception as e:
        print(f"❌ Ошибка при обработке '{query}': {e}")
        return 0

def main():
    print("🚀 Начинаю парсинг таблицы карточек...")
    cards = parse_markdown_table(MD_FILE)
    print(f"📋 Найдено карточек: {len(cards)}")
    
    print(f"\n📥 Начинаю скачивание {VARIANTS_COUNT} вариантов для каждой карточки...\n")
    
    total_downloaded = 0
    total_skipped = 0
    total_errors = 0
    
    for i, card in enumerate(cards, 1):
        print(f"[{i}/{len(cards)}] Обрабатываю: {card['name']}")
        downloaded = download_image_variants(card['name'], card['file_path'], API_KEY, VARIANTS_COUNT)
        
        if downloaded > 0:
            total_downloaded += downloaded
        else:
            total_errors += 1
    
    print(f"\n✅ Готово!")
    print(f"📊 Статистика:")
    print(f"   💾 Скачано вариантов: {total_downloaded}")
    print(f"   ❌ Ошибок: {total_errors}")
    print(f"\n💡 Теперь вы можете выбрать лучшие варианты и переименовать их!")

if __name__ == "__main__":
    main()

