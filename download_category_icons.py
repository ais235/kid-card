import os
import requests
from urllib.parse import quote

# 🔑 Pixabay API key
API_KEY = "53095485-a1b4901e48520f2223618ac37"

# 📁 Папка для иконок категорий
CATEGORIES_DIR = "images/categories"

# 📋 Список категорий с их русскими названиями для поиска
CATEGORIES = [
    {
        "id": "animals",
        "name": "Животные",
        "filename": "animals_main.png",
        "search_query": "animals"  # Можно изменить на русское название
    },
    {
        "id": "food",
        "name": "Еда",
        "filename": "food_main.png",
        "search_query": "food"
    },
    {
        "id": "home",
        "name": "Дом и быт",
        "filename": "home_main.png",
        "search_query": "home furniture"
    },
    {
        "id": "transport",
        "name": "Транспорт",
        "filename": "transport_main.png",
        "search_query": "transport vehicles"
    },
    {
        "id": "colors",
        "name": "Цвета",
        "filename": "colors_main.png",
        "search_query": "colors rainbow"
    },
    {
        "id": "plants",
        "name": "Растения",
        "filename": "plants_main.png",
        "search_query": "plants flowers"
    },
    {
        "id": "professions",
        "name": "Профессии",
        "filename": "professions_main.png",
        "search_query": "professions jobs"
    },
    {
        "id": "medicine",
        "name": "Медицина",
        "filename": "medicine_main.png",
        "search_query": "medicine health"
    },
    {
        "id": "outdoor",
        "name": "На улице",
        "filename": "outdoor_main.png",
        "search_query": "outdoor street"
    },
    {
        "id": "car_brands",
        "name": "Марки машин",
        "filename": "car_brands_main.png",
        "search_query": "car brands logo"
    }
]

def download_category_icon(category, api_key):
    """Скачивает иконку категории с Pixabay"""
    filepath = os.path.join(CATEGORIES_DIR, category["filename"])
    
    # Пропуск, если уже скачано
    if os.path.exists(filepath):
        print(f"✅ Уже скачано: {filepath}")
        return True
    
    # Создаём папки
    os.makedirs(CATEGORIES_DIR, exist_ok=True)
    
    # Запрос к Pixabay (photo, квадратные, безопасный поиск)
    url = f"https://pixabay.com/api/?key={api_key}&q={quote(category['search_query'])}&image_type=photo&per_page=5&safesearch=true"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("hits"):
            print(f"⚠️ Не найдено изображений для: {category['name']} ({category['search_query']})")
            return False
        
        # Ищем квадратное изображение (примерно 1:1 соотношение)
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
            print(f"⚠️ Нет URL для изображения: {category['name']}")
            return False
        
        # Скачиваем изображение
        img_response = requests.get(img_url)
        img_response.raise_for_status()
        img_data = img_response.content
        
        # Сохраняем
        with open(filepath, "wb") as f_out:
            f_out.write(img_data)
        
        print(f"💾 Сохранено: {filepath}")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка при обработке '{category['name']}': {e}")
        return False

def main():
    print("🚀 Начинаю скачивание иконок категорий...\n")
    
    success_count = 0
    skip_count = 0
    error_count = 0
    
    for i, category in enumerate(CATEGORIES, 1):
        print(f"[{i}/{len(CATEGORIES)}] Обрабатываю: {category['name']}")
        result = download_category_icon(category, API_KEY)
        
        if result:
            if os.path.exists(os.path.join(CATEGORIES_DIR, category["filename"])):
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




