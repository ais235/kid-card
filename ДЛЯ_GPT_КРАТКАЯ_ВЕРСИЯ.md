# 🚀 Краткая информация о проекте для GPT

## Что это за приложение?
**Развивающие карточки** - Android приложение для обучения детей словам на 3 языках (русский, английский, испанский) через интерактивные карточки с картинками и звуками.

---

## 🛠️ Технологии
- **Язык:** Kotlin
- **UI:** Jetpack Compose (Material3)
- **Архитектура:** MVVM
- **Навигация:** Navigation Compose
- **Минимальный Android:** 7.0 (API 24)
- **Target SDK:** 34

---

## 📁 Ключевые файлы

### Код:
```
app/src/main/java/com/educationalcards/app/
├── MainActivity.kt              - точка входа
├── data/
│   ├── CardModel.kt            - модели данных
│   └── CardRepository.kt       - работа с JSON
├── viewmodel/
│   └── CardViewModel.kt        - вся бизнес-логика
└── ui/
    ├── MainScreen.kt           - экран с категориями
    ├── CategoryScreen.kt       - экран с карточками
    └── components/
        └── CardItem.kt         - компонент карточки
```

### Ресурсы:
```
app/src/main/assets/
├── cards.json                  - база данных карточек
├── images/                     - PNG изображения (150x150px)
└── sounds/                     - MP3 звуковые файлы
```

---

## 📊 Модель данных (cards.json)

```json
{
  "animals": [
    {
      "name": "Собака",
      "image": "dog.png",
      "sound": "dog.mp3",
      "en": "Dog",
      "es": "Perro"
    }
  ],
  "food": [...],
  "furniture": [...],
  "transport": [...],
  "toys": [...]
}
```

**Правила:**
- `sound` опционально (если нет - кнопка не появится)
- Изображения: PNG, 150x150px, в `assets/images/`
- Звуки: MP3/OGG, 1-3 сек, в `assets/sounds/`

---

## 🎯 Основной функционал

### Что умеет:
1. **5 категорий карточек:** животные, еда, мебель, транспорт, игрушки
2. **Озвучка слов:** через Android TextToSpeech (оффлайн)
3. **Звуковые эффекты:** через MediaPlayer (локальные MP3)
4. **Свайп-навигация:** влево/вправо между карточками
5. **Мультиязычность:** русский, английский, испанский

### Что НЕ умеет:
- Сохранение прогресса
- Викторины/тесты
- Интернет (полностью оффлайн)
- Запись голоса

---

## 🧠 Архитектура

### Навигация:
```
MainActivity
    ↓
NavHost
    ├── "main" → MainScreen (сетка категорий)
    └── "category/{key}" → CategoryScreen (карточки с свайпами)
```

### ViewModel (CardViewModel.kt):
**Состояния:**
- `categories: List<CategoryData>` - все категории
- `currentCategory: CategoryData?` - текущая категория
- `cards: List<CardModel>` - карточки текущей категории
- `currentCardIndex: Int` - индекс текущей карточки
- `isTtsReady: Boolean` - готовность озвучки

**Ключевые методы:**
- `selectCategory(category)` - выбор категории
- `nextCard()` / `previousCard()` - навигация
- `speakText(text, language)` - озвучка через TTS
- `playAnimalSound(card)` - воспроизведение звука через MediaPlayer

---

## 🎨 UI структура

### MainScreen:
- Сетка 2x2 категорий
- Цветные карточки (пастельные тона)
- Клик → переход в CategoryScreen

### CategoryScreen:
- Полноэкранная карточка
- Свайпы влево/вправо
- Индикаторы прогресса (точки)
- Кнопка "Назад"

### CardItem (структура):
```
┌─────────────────────┐
│    🔊 (кнопка)      │  ← Фиолетовая кнопка (если есть sound)
│                     │
│   [Изображение]     │  ← Большое изображение
│                     │
├─────────────────────┤
│  Собака (красный)   │  ← Русский (кликабельно)
│  Dog (зеленый)      │  ← Английский (кликабельно)
│  Perro (оранжевый)  │  ← Испанский (кликабельно)
└─────────────────────┘
```

---

## 🔊 Система озвучки

### 1. TextToSpeech (произношение слов)
- **Что:** Встроенная система Android
- **Когда:** Клик на название карточки
- **Языки:** ru, en, es
- **Интернет:** ❌ Не нужен

### 2. MediaPlayer (звуковые эффекты)
- **Что:** Воспроизведение локальных MP3
- **Когда:** Клик на кнопку 🔊
- **Файлы:** `assets/sounds/{filename}.mp3`
- **Интернет:** ❌ Не нужен

**Важно:** Звуковые файлы НЕ включены в проект, их нужно скачать с бесплатных сайтов (Mixkit, Pixabay, Freesound).

---

## 🎨 Цветовая схема

```kotlin
// Основные
Primary = #FF6B6B (красный)
Background = #F5F5F5 (светло-серый)

// Категории
Animals = #FFB3BA (розовый)
Food = #FFDFBA (персиковый)
Furniture = #FFF4BA (желтый)
Transport = #BAFFC9 (зеленый)
Toys = #BAE1FF (голубой)

// Языки
Russian = #FF6B6B (красный)
English = #4CAF50 (зеленый)
Spanish = #FF9800 (оранжевый)

// Элементы
SoundButton = #9C27B0 (фиолетовый)
```

---

## 📦 Зависимости

```gradle
// Compose
implementation platform('androidx.compose:compose-bom:2023.10.01')
implementation 'androidx.compose.material3:material3'

// Navigation
implementation 'androidx.navigation:navigation-compose:2.7.5'

// ViewModel
implementation 'androidx.lifecycle:lifecycle-viewmodel-compose:2.6.2'

// JSON
implementation 'com.google.code.gson:gson:2.10.1'

// Images
implementation 'io.coil-kt:coil-compose:2.5.0'
```

---

## 🔄 Как добавить новую карточку

### Шаги:
1. Создать PNG изображение (150x150px)
2. Положить в `app/src/main/assets/images/`
3. (Опционально) Скачать MP3 звук
4. Положить в `app/src/main/assets/sounds/`
5. Добавить в `cards.json`:

```json
{
  "name": "Новое животное",
  "image": "new.png",
  "sound": "new.mp3",
  "en": "New",
  "es": "Nuevo"
}
```

6. Запустить приложение - готово!

---

## 🔄 Как добавить новую категорию

### Требует изменения кода:

1. **CardsData.kt:**
```kotlin
val newCategory: List<CardModel>? = null
```

2. **CardRepository.kt:**
```kotlin
val categoryNames = mapOf(
    "newCategory" to "Новая Категория"
)
cardsData.newCategory?.let {
    categories.add(CategoryData("newCategory", "Новая Категория", it))
}
```

3. **MainScreen.kt (цвет):**
```kotlin
val colors = mapOf(
    "newCategory" to Color(0xFFABCDEF)
)
```

4. **cards.json:**
```json
"newCategory": [...]
```

---

## 🐛 Типичные проблемы

### 1. Звук не воспроизводится
**Причина:** Файл не найден в `assets/sounds/`  
**Решение:** Проверить имя файла и путь

### 2. TTS не работает
**Причина:** Язык не установлен на устройстве  
**Решение:** Установить языковой пакет в настройках Android

### 3. Изображение не загружается
**Причина:** Неправильное имя файла или путь  
**Решение:** Проверить `assets/images/{filename}`

### 4. Приложение не запускается
**Причина:** Gradle не синхронизирован  
**Решение:** Sync Project with Gradle Files

---

## 📈 Идеи для улучшения

### Легкие:
- ✅ Добавить больше карточек
- ✅ Добавить больше звуков
- ✅ Изменить цветовую схему
- ✅ Добавить анимации

### Средние:
- 🔄 Режим викторины (выбор правильного ответа)
- 🔄 Сохранение прогресса (SharedPreferences)
- 🔄 Настройки (размер текста, скорость TTS)
- 🔄 Статистика (сколько карточек пройдено)

### Сложные:
- 🔮 База данных Room (вместо JSON)
- 🔮 Запись голоса ребенка
- 🔮 Загружаемые паки карточек
- 🔮 Синхронизация с облаком
- 🔮 Геймификация (очки, награды)

---

## 📝 Важные детали для разработки

### Жизненный цикл:
```
onCreate() 
  → CardViewModel создается
  → loadCategories() - загрузка JSON
  → initializeTTS() - инициализация озвучки
  → MainScreen отображается
```

### Смена карточек:
```
Свайп влево: 
  nextCard() → index = (index + 1) % size → fadeOut/fadeIn

Свайп вправо:
  previousCard() → index = (index - 1) → fadeOut/fadeIn
```

### Озвучка:
```
Клик на слово:
  → onSpeakText(text, language)
  → speakText() в ViewModel
  → TTS.setLanguage(locale)
  → TTS.speak()

Клик на 🔊:
  → onPlaySound()
  → playAnimalSound(card)
  → MediaPlayer загружает MP3
  → MediaPlayer.start()
```

---

## 🎯 Текущее состояние

### ✅ Работает:
- Навигация
- Отображение карточек
- TTS озвучка
- MediaPlayer звуки
- Свайпы
- Анимации

### ⚠️ Требует действий:
- Скачать звуковые файлы

### ❌ Не реализовано:
- Викторины
- Сохранение прогресса
- Статистика
- Настройки

---

## 📞 Ссылки на документацию

### Подробная документация:
- `ТЕХНИЧЕСКАЯ_ДОКУМЕНТАЦИЯ.md` - полное описание

### Руководства:
- `ИНСТРУКЦИЯ_ЗАПУСКА.md` - как запустить
- `СКАЧАТЬ_ЗВУКИ.md` - где взять звуки
- `IMAGE_REQUIREMENTS.md` - требования к изображениям

---

**Версия:** 1.0  
**Статус:** Готово к использованию  
**Дата:** 31 октября 2025

