package com.educationalcards.app.data

/**
 * Модель языка приложения
 * @param code код языка (ru, en, es, etc.)
 * @param name название языка на русском
 * @param native название языка на нативном языке
 */
data class Language(
    val code: String,
    val name: String,
    val native: String
)

/**
 * Настройки приложения
 * @param availableLanguages список доступных языков
 * @param defaultCardLanguages языки по умолчанию для карточек (3 языка)
 * @param defaultInterfaceLanguage язык интерфейса по умолчанию
 */
data class Settings(
    val availableLanguages: List<Language>,
    val defaultCardLanguages: List<String>,
    val defaultInterfaceLanguage: String
)

/**
 * Модель карточки для отображения (новая структура v2.0)
 * @param id уникальный идентификатор карточки
 * @param image путь к файлу изображения (относительно assets/images/)
 * @param sound путь к файлу звука (опционально, для животных и т.д.)
 * @param translations словарь переводов {код_языка: перевод}
 */
data class CardModel(
    val id: String,
    val image: String,
    val sound: String? = null,
    val translations: Map<String, String>
)

/**
 * Модель подкатегории с карточками
 * @param id уникальный идентификатор подкатегории
 * @param key ключ подкатегории (например, "domestic_animals")
 * @param icon путь к иконке подкатегории
 * @param translations словарь переводов названия подкатегории
 * @param cards список карточек в подкатегории
 */
data class SubcategoryData(
    val id: String,
    val key: String,
    val icon: String,
    val translations: Map<String, String>,
    val cards: List<CardModel>
)

/**
 * Модель категории карточек (новая структура v2.0)
 * @param id уникальный идентификатор категории
 * @param key ключ категории (например, "animals")
 * @param icon путь к иконке категории
 * @param translations словарь переводов названия категории
 * @param hasSubcategories есть ли подкатегории
 * @param subcategories список подкатегорий (если hasSubcategories = true)
 * @param cards список карточек напрямую (если hasSubcategories = false)
 */
data class CategoryData(
    val id: String,
    val key: String,
    val icon: String,
    val translations: Map<String, String>,
    val hasSubcategories: Boolean = false,
    val subcategories: List<SubcategoryData>? = null,
    val cards: List<CardModel>? = null
)

/**
 * Корневая модель для JSON файла (новая структура v2.0)
 * @param version версия структуры данных
 * @param settings настройки приложения
 * @param categories список всех категорий
 */
data class CardsData(
    val version: String = "2.0",
    val settings: Settings,
    val categories: List<CategoryData>
)
