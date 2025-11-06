import os
import requests
import time
import base64
from io import BytesIO

# 🔑 API ключи (нужно будет получить)
# Вариант 1: Hugging Face Inference API (бесплатный, но медленнее)
HUGGINGFACE_API_KEY = None  # Получить на https://huggingface.co/settings/tokens
HUGGINGFACE_MODEL = "stabilityai/stable-diffusion-xl-base-1.0"

# Вариант 2: OpenAI DALL-E (платный, но быстрый и качественный)
OPENAI_API_KEY = None  # Получить на https://platform.openai.com/api-keys

# Вариант 3: Stability AI (платный, но качественный)
STABILITY_API_KEY = None  # Получить на https://platform.stability.ai/

# 📄 Путь к MD файлу с таблицей карточек
MD_FILE = "ТАБЛИЦА_ВСЕХ_КАРТОЧЕК.md"

# 📁 Папка, куда будут сохраняться изображения
BASE_DIR = "images"

# Категория и подкатегория для фильтрации
FILTER_CATEGORY = "Медицина"
FILTER_SUBCATEGORY = "В больнице"  # None = все подкатегории

def parse_markdown_table(md_file, filter_category=None, filter_subcategory=None):
    """Парсит MD таблицу и извлекает названия карточек и пути к файлам"""
    cards = []
    current_category = None
    current_subcategory = None
    
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    for line in lines:
        if line.startswith('|') and '№' not in line and '---' not in line:
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 5:
                category = parts[2].strip()
                subcategory = parts[3].strip()
                name = parts[4].strip()
                file_path = parts[5].strip()
                
                if category:
                    current_category = category
                if subcategory:
                    current_subcategory = subcategory
                
                file_path = file_path.replace('`', '').strip()
                
                if name and file_path:
                    # Фильтруем по категории и подкатегории
                    if filter_category and current_category != filter_category:
                        continue
                    if filter_subcategory and current_subcategory != filter_subcategory:
                        continue
                    
                    cards.append({
                        'name': name,
                        'file_path': file_path,
                        'category': current_category or 'Неизвестно',
                        'subcategory': current_subcategory or 'Неизвестно'
                    })
    
    return cards

def create_prompt(russian_name, category="medical"):
    """
    Создает промпт для генерации изображения.
    Оптимизирован для детских карточек: изолированные объекты на белом фоне.
    """
    # Словарь переводов для создания английских промптов
    translations = {
        "Бинт": "medical bandage",
        "Больница": "hospital building",
        "Кабинет": "doctor's office room",
        "Рентген": "x-ray medical image",
        "Стетоскоп": "stethoscope medical instrument",
        "Таблетки": "medicine pills tablets",
        "Термометр": "medical thermometer",
        "Шприц": "medical syringe",
    }
    
    english_name = translations.get(russian_name, russian_name)
    
    # Промпт для детской карточки: простой, понятный, изолированный объект
    prompt = (
        f"A simple, clear illustration of {english_name}, "
        f"isolated on a pure white background, "
        f"child-friendly style, bright colors, "
        f"professional medical photography, "
        f"centered composition, high quality, "
        f"suitable for educational cards"
    )
    
    return prompt

def generate_with_huggingface(prompt, api_key):
    """Генерирует изображение через Hugging Face Inference API"""
    if not api_key:
        return None
    
    API_URL = f"https://api-inference.huggingface.co/models/{HUGGINGFACE_MODEL}"
    headers = {"Authorization": f"Bearer {api_key}"}
    
    payload = {
        "inputs": prompt,
        "parameters": {
            "num_inference_steps": 30,
            "guidance_scale": 7.5,
            "width": 1024,
            "height": 1024
        }
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
        
        if response.status_code == 200:
            return response.content
        elif response.status_code == 503:
            # Модель загружается, нужно подождать
            print("   Модель загружается, жду 30 секунд...")
            time.sleep(30)
            return generate_with_huggingface(prompt, api_key)
        else:
            print(f"   Ошибка Hugging Face: {response.status_code} - {response.text[:200]}")
            return None
    except Exception as e:
        print(f"   Ошибка при генерации через Hugging Face: {e}")
        return None

def generate_with_openai(prompt, api_key):
    """Генерирует изображение через OpenAI DALL-E"""
    if not api_key:
        return None
    
    API_URL = "https://api.openai.com/v1/images/generations"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "dall-e-3",
        "prompt": prompt,
        "n": 1,
        "size": "1024x1024",
        "quality": "standard",
        "style": "natural"
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        
        if response.status_code == 200:
            data = response.json()
            image_url = data["data"][0]["url"]
            
            # Скачиваем изображение
            img_response = requests.get(image_url)
            return img_response.content
        else:
            print(f"   Ошибка OpenAI: {response.status_code} - {response.text[:200]}")
            return None
    except Exception as e:
        print(f"   Ошибка при генерации через OpenAI: {e}")
        return None

def generate_with_stability(prompt, api_key):
    """Генерирует изображение через Stability AI"""
    if not api_key:
        return None
    
    API_URL = "https://api.stability.ai/v2beta/stable-image/generate/core"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "image/png"
    }
    
    data = {
        "prompt": prompt,
        "output_format": "png",
        "aspect_ratio": "1:1",
        "seed": 0,
        "cfg_scale": 7,
        "samples": 1
    }
    
    try:
        response = requests.post(API_URL, headers=headers, data=data, timeout=60)
        
        if response.status_code == 200:
            return response.content
        else:
            print(f"   Ошибка Stability AI: {response.status_code} - {response.text[:200]}")
            return None
    except Exception as e:
        print(f"   Ошибка при генерации через Stability AI: {e}")
        return None

def generate_image(prompt, provider="huggingface"):
    """Генерирует изображение используя указанный провайдер"""
    if provider == "openai" and OPENAI_API_KEY:
        return generate_with_openai(prompt, OPENAI_API_KEY)
    elif provider == "stability" and STABILITY_API_KEY:
        return generate_with_stability(prompt, STABILITY_API_KEY)
    elif provider == "huggingface" and HUGGINGFACE_API_KEY:
        return generate_with_huggingface(prompt, HUGGINGFACE_API_KEY)
    else:
        print(f"   Провайдер '{provider}' не настроен или ключ отсутствует")
        return None

def save_image(image_data, filepath):
    """Сохраняет изображение в файл"""
    if filepath.startswith('images/'):
        filepath = filepath[7:]
    
    full_path = os.path.join(BASE_DIR, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    
    with open(full_path, "wb") as f:
        f.write(image_data)

def main():
    import sys
    import io
    
    # Исправляем кодировку для Windows
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 60)
    print("ГЕНЕРАЦИЯ ИЗОБРАЖЕНИЙ ДЛЯ КАРТОЧЕК ЧЕРЕЗ AI")
    print("=" * 60)
    print("\nПроверка настроек API...")
    
    # Определяем какой провайдер использовать
    provider = None
    if OPENAI_API_KEY:
        provider = "openai"
        print("[OK] OpenAI DALL-E настроен")
    elif STABILITY_API_KEY:
        provider = "stability"
        print("[OK] Stability AI настроен")
    elif HUGGINGFACE_API_KEY:
        provider = "huggingface"
        print("[OK] Hugging Face настроен")
    else:
        print("\n[ОШИБКА] Ни один API не настроен!")
        print("\nДля использования скрипта нужно:")
        print("1. Получить API ключ (один из вариантов):")
        print("   - Hugging Face (бесплатно): https://huggingface.co/settings/tokens")
        print("   - OpenAI DALL-E (платно): https://platform.openai.com/api-keys")
        print("   - Stability AI (платно): https://platform.stability.ai/")
        print("\n2. Установить ключ в начале файла generate_images_ai.py")
        print("   Например: HUGGINGFACE_API_KEY = 'ваш_ключ'")
        return
    
    print(f"\nИспользуется провайдер: {provider.upper()}")
    
    print("\nПарсинг таблицы карточек...")
    cards = parse_markdown_table(MD_FILE, FILTER_CATEGORY, FILTER_SUBCATEGORY)
    
    if FILTER_SUBCATEGORY:
        print(f"Найдено карточек в категории '{FILTER_CATEGORY}' -> '{FILTER_SUBCATEGORY}': {len(cards)}")
    elif FILTER_CATEGORY:
        print(f"Найдено карточек в категории '{FILTER_CATEGORY}': {len(cards)}")
    else:
        print(f"Найдено карточек: {len(cards)}")
    
    if not cards:
        print("Карточки не найдены!")
        return
    
    print(f"\nНачинаю генерацию изображений...\n")
    
    success_count = 0
    error_count = 0
    
    for i, card in enumerate(cards, 1):
        print(f"[{i}/{len(cards)}] {card['name']} ({card['subcategory']})")
        
        # Пропуск, если уже существует
        filepath = card['file_path']
        if filepath.startswith('images/'):
            filepath = filepath[7:]
        full_path = os.path.join(BASE_DIR, filepath)
        
        if os.path.exists(full_path):
            print(f"   [SKIP] Уже существует: {full_path}")
            continue
        
        # Создаем промпт
        prompt = create_prompt(card['name'], card['category'])
        print(f"   Промпт: {prompt[:100]}...")
        
        # Генерируем изображение
        print(f"   Генерирую через {provider}...")
        image_data = generate_image(prompt, provider)
        
        if image_data:
            # Сохраняем
            save_image(image_data, card['file_path'])
            print(f"   [OK] Сохранено: {full_path}")
            success_count += 1
        else:
            print(f"   [ERROR] Не удалось сгенерировать изображение")
            error_count += 1
        
        # Задержка между запросами (чтобы не превысить лимиты API)
        if i < len(cards):
            if provider == "openai":
                time.sleep(2)  # DALL-E требует задержку
            elif provider == "stability":
                time.sleep(1)
            else:
                time.sleep(5)  # Hugging Face медленнее
    
    print(f"\n" + "=" * 60)
    print(f"ГОТОВО!")
    print(f"Статистика:")
    print(f"   Сгенерировано: {success_count}")
    print(f"   Ошибок: {error_count}")
    print(f"=" * 60)

if __name__ == "__main__":
    main()




