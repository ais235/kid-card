import os
import json
from PIL import Image

# 📄 Путь к JSON файлу с карточками
CARDS_JSON = "app/src/main/assets/cards.json"

# 📁 Папки для иконок
CATEGORIES_DIR = "images/categories"
SUBCATEGORIES_DIR = "images/subcategories"
ASSETS_IMAGES_DIR = "app/src/main/assets/images"

# Размер итоговой иконки
ICON_SIZE = 512  # 512x512 пикселей

def load_cards_data():
    """Загружает данные карточек из JSON"""
    with open(CARDS_JSON, 'r', encoding='utf-8') as f:
        return json.load(f)

def create_composite_image(image_paths, output_path, size=ICON_SIZE):
    """
    Создает составное изображение из 4 картинок в сетке 2x2
    @param image_paths: список из 4 путей к изображениям
    @param output_path: путь для сохранения итогового изображения
    @param size: размер итогового изображения (квадратное)
    """
    if len(image_paths) < 4:
        print(f"   ⚠️ Недостаточно изображений (нужно 4, получено {len(image_paths)})")
        return False
    
    # Размер одной картинки в сетке
    tile_size = size // 2
    
    # Создаем новое изображение
    composite = Image.new('RGB', (size, size), color='white')
    
    try:
        # Загружаем и размещаем 4 картинки
        positions = [
            (0, 0),           # Верхний левый
            (tile_size, 0),   # Верхний правый
            (0, tile_size),  # Нижний левый
            (tile_size, tile_size)  # Нижний правый
        ]
        
        for i, img_path in enumerate(image_paths[:4]):
            try:
                # Проверяем путь - может быть относительно assets или images
                full_path = None
                if os.path.exists(img_path):
                    full_path = img_path
                elif os.path.exists(os.path.join(ASSETS_IMAGES_DIR, img_path)):
                    full_path = os.path.join(ASSETS_IMAGES_DIR, img_path)
                elif img_path.startswith('images/'):
                    # Убираем префикс images/
                    rel_path = img_path[7:]
                    if os.path.exists(os.path.join(ASSETS_IMAGES_DIR, rel_path)):
                        full_path = os.path.join(ASSETS_IMAGES_DIR, rel_path)
                elif os.path.exists(os.path.join("images", img_path)):
                    full_path = os.path.join("images", img_path)
                
                if not full_path or not os.path.exists(full_path):
                    print(f"   ⚠️ Файл не найден: {img_path}")
                    continue
                
                # Загружаем изображение
                img = Image.open(full_path)
                # Конвертируем в RGB если нужно
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Изменяем размер с сохранением пропорций и обрезкой (fillMaxSize)
                # Сначала масштабируем так, чтобы заполнить всю область
                img_ratio = img.width / img.height
                target_ratio = 1.0  # tile_size / tile_size = 1.0 (квадрат)
                
                if img_ratio > target_ratio:
                    # Изображение шире - подгоняем по высоте
                    new_height = tile_size
                    new_width = int(tile_size * img_ratio)
                else:
                    # Изображение выше - подгоняем по ширине
                    new_width = tile_size
                    new_height = int(tile_size / img_ratio)
                
                # Масштабируем с высоким качеством
                img_resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
                # Обрезаем до квадрата (центрированная обрезка)
                if new_width > tile_size:
                    left = (new_width - tile_size) // 2
                    img_resized = img_resized.crop((left, 0, left + tile_size, tile_size))
                elif new_height > tile_size:
                    top = (new_height - tile_size) // 2
                    img_resized = img_resized.crop((0, top, tile_size, top + tile_size))
                
                # Вставляем в составное изображение
                x, y = positions[i]
                composite.paste(img_resized, (x, y))
                
            except Exception as e:
                print(f"   ⚠️ Ошибка при обработке {img_path}: {e}")
                continue
        
        # Сохраняем составное изображение
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        composite.save(output_path, 'PNG', optimize=True)
        print(f"   ✅ Создано: {output_path}")
        return True
        
    except Exception as e:
        print(f"   ❌ Ошибка при создании составного изображения: {e}")
        return False

def generate_subcategory_icon(subcategory, cards_data):
    """
    Генерирует иконку подкатегории из первых 4 карточек
    @param subcategory: данные подкатегории
    @param cards_data: все данные карточек
    """
    subcategory_key = subcategory.get('key', '')
    icon_path = subcategory.get('icon', '')
    
    if not icon_path:
        print(f"   ⚠️ Нет пути к иконке для подкатегории: {subcategory_key}")
        return False
    
    # Получаем карточки из подкатегории
    cards = subcategory.get('cards', [])
    
    if len(cards) < 4:
        print(f"   ⚠️ Недостаточно карточек в подкатегории {subcategory_key} (нужно минимум 4)")
        return False
    
    # Берем первые 4 карточки
    image_paths = [card.get('image', '') for card in cards[:4]]
    
    # Убираем префикс images/ если есть, для правильного пути
    clean_paths = []
    for path in image_paths:
        if path.startswith('images/'):
            path = path[7:]
        clean_paths.append(path)
    
    # Путь для сохранения иконки
    if icon_path.startswith('images/'):
        icon_path = icon_path[7:]
    
    output_path = os.path.join(ASSETS_IMAGES_DIR, icon_path)
    
    print(f"   📋 Подкатегория: {subcategory_key}")
    print(f"   📸 Карточки: {[card.get('id', '') for card in cards[:4]]}")
    
    return create_composite_image(clean_paths, output_path)

def generate_category_icon(category, cards_data):
    """
    Генерирует иконку категории из первых картинок первых 4 подкатегорий
    @param category: данные категории
    @param cards_data: все данные карточек
    """
    category_key = category.get('key', '')
    icon_path = category.get('icon', '')
    
    if not icon_path:
        print(f"   ⚠️ Нет пути к иконке для категории: {category_key}")
        return False
    
    # Получаем подкатегории
    subcategories = category.get('subcategories', [])
    
    if not subcategories or len(subcategories) == 0:
        # Если нет подкатегорий, берем первые 4 карточки напрямую
        cards = category.get('cards', [])
        if not cards or len(cards) < 4:
            print(f"   ⚠️ Недостаточно карточек в категории {category_key} (нужно минимум 4, есть {len(cards) if cards else 0})")
            return False
        
        image_paths = [card.get('image', '') for card in cards[:4]]
        print(f"   📋 Категория: {category_key} (без подкатегорий)")
        print(f"   📸 Карточки: {[card.get('id', '') for card in cards[:4]]}")
    else:
        # Берем картинки из подкатегорий, чтобы набрать 4 изображения
        image_paths = []
        used_subcats = []
        subcats_count = len(subcategories)
        
        if subcats_count >= 4:
            # Если подкатегорий 4 или больше, берем по одной картинке из каждой
            for subcat in subcategories[:4]:
                cards = subcat.get('cards', [])
                if cards and len(cards) > 0:
                    first_card_image = cards[0].get('image', '')
                    if first_card_image:
                        image_paths.append(first_card_image)
                        used_subcats.append(subcat.get('key', ''))
        else:
            # Если подкатегорий меньше 4, берем несколько картинок из каждой
            # Например, если 2 подкатегории - по 2 картинки, если 1 - все 4 из неё
            cards_per_subcat = 4 // subcats_count
            remainder = 4 % subcats_count
            
            for i, subcat in enumerate(subcategories):
                cards = subcat.get('cards', [])
                if not cards or len(cards) == 0:
                    continue
                
                # Берем нужное количество картинок из этой подкатегории
                take = cards_per_subcat + (1 if i < remainder else 0)
                for card in cards[:take]:
                    card_image = card.get('image', '')
                    if card_image and len(image_paths) < 4:
                        image_paths.append(card_image)
                        if subcat.get('key', '') not in used_subcats:
                            used_subcats.append(subcat.get('key', ''))
        
        if len(image_paths) < 4:
            print(f"   ⚠️ Недостаточно картинок в подкатегориях категории {category_key} (нужно 4, есть {len(image_paths)})")
            print(f"   📋 Найдено подкатегорий: {len(subcategories)}, картинок: {len(image_paths)}")
            return False
        
        print(f"   📋 Категория: {category_key}")
        print(f"   📸 Подкатегории: {used_subcats}")
    
    # Убираем префикс images/ если есть
    clean_paths = []
    for path in image_paths:
        if not path:
            continue
        if path.startswith('images/'):
            path = path[7:]
        clean_paths.append(path)
    
    if len(clean_paths) < 4:
        print(f"   ⚠️ Недостаточно валидных путей к изображениям (нужно 4, есть {len(clean_paths)})")
        return False
    
    # Путь для сохранения иконки
    if icon_path.startswith('images/'):
        icon_path = icon_path[7:]
    
    output_path = os.path.join(ASSETS_IMAGES_DIR, icon_path)
    
    return create_composite_image(clean_paths, output_path)

def main():
    print("=" * 60)
    print("ГЕНЕРАЦИЯ СОСТАВНЫХ ИКОНОК ДЛЯ КАТЕГОРИЙ И ПОДКАТЕГОРИЙ")
    print("=" * 60)
    print("\nЗагружаю данные карточек...")
    
    try:
        cards_data = load_cards_data()
        categories = cards_data.get('categories', [])
        
        print(f"Найдено категорий: {len(categories)}\n")
        
        categories_success = 0
        categories_skipped = 0
        subcategories_success = 0
        subcategories_skipped = 0
        
        for category in categories:
            category_key = category.get('key', 'unknown')
            print(f"\n[{categories_success + categories_skipped + 1}/{len(categories)}] Категория: {category_key}")
            
            # Генерируем иконку категории
            if generate_category_icon(category, cards_data):
                categories_success += 1
            else:
                categories_skipped += 1
            
            # Генерируем иконки подкатегорий
            subcategories = category.get('subcategories', [])
            if subcategories:
                print(f"   Генерирую иконки для {len(subcategories)} подкатегорий...")
                for i, subcategory in enumerate(subcategories, 1):
                    print(f"   [{i}/{len(subcategories)}] ", end="")
                    if generate_subcategory_icon(subcategory, cards_data):
                        subcategories_success += 1
                    else:
                        subcategories_skipped += 1
        
        print(f"\n" + "=" * 60)
        print("ГОТОВО!")
        print(f"Статистика:")
        print(f"   Категории: ✅ {categories_success}, ⚠️ {categories_skipped}")
        print(f"   Подкатегории: ✅ {subcategories_success}, ⚠️ {subcategories_skipped}")
        print(f"=" * 60)
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

