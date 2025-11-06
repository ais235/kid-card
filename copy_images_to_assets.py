import os
import shutil
from pathlib import Path

# 📁 Источник - новые скачанные изображения
SOURCE_DIR = "images"

# 📁 Назначение - папка assets приложения
ASSETS_DIR = "app/src/main/assets/images"

def copy_images():
    """Копирует новые изображения в папку assets приложения"""
    
    if not os.path.exists(SOURCE_DIR):
        print(f"❌ Папка {SOURCE_DIR} не найдена!")
        return
    
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR, exist_ok=True)
        print(f"✅ Создана папка {ASSETS_DIR}")
    
    copied_count = 0
    skipped_count = 0
    
    # Проходим по всем файлам и папкам в images/
    for root, dirs, files in os.walk(SOURCE_DIR):
        # Вычисляем относительный путь от images/
        rel_path = os.path.relpath(root, SOURCE_DIR)
        
        # Если мы в корне images/, создаем папку в assets
        if rel_path == ".":
            target_dir = ASSETS_DIR
        else:
            target_dir = os.path.join(ASSETS_DIR, rel_path)
        
        # Создаем папку назначения, если её нет
        os.makedirs(target_dir, exist_ok=True)
        
        # Копируем все PNG файлы
        for file in files:
            if file.lower().endswith('.png'):
                source_file = os.path.join(root, file)
                target_file = os.path.join(target_dir, file)
                
                # Пропускаем, если файл уже существует и одинаковый
                if os.path.exists(target_file):
                    # Проверяем размер файлов
                    if os.path.getsize(source_file) == os.path.getsize(target_file):
                        skipped_count += 1
                        continue
                
                # Копируем файл
                shutil.copy2(source_file, target_file)
                copied_count += 1
                print(f"💾 Скопировано: {rel_path}/{file}")
    
    print(f"\n✅ Готово!")
    print(f"📊 Статистика:")
    print(f"   💾 Скопировано новых: {copied_count}")
    print(f"   ⏭️  Пропущено (уже были): {skipped_count}")

if __name__ == "__main__":
    copy_images()





