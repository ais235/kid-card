package com.educationalcards.app.data

import android.content.Context
import com.google.gson.Gson

/**
 * Репозиторий для работы с карточками (версия 2.0)
 * Читает данные из assets/cards.json
 */
class CardRepository(private val context: Context) {
    
    private val gson = Gson()
    private var cachedData: CardsData? = null
    
    /**
     * Загружает и кэширует данные из JSON файла
     * @return объект CardsData с полной структурой
     */
    private fun loadData(): CardsData {
        if (cachedData == null) {
            val json = loadJsonFromAssets("cards.json")
            cachedData = gson.fromJson(json, CardsData::class.java)
        }
        return cachedData!!
    }
    
    /**
     * Получает настройки приложения из JSON
     * @return объект Settings с доступными языками
     */
    fun getSettings(): Settings {
        return loadData().settings
    }
    
    /**
     * Получает все категории из JSON файла
     * @return список категорий
     */
    fun getAllCategories(): List<CategoryData> {
        return loadData().categories
    }
    
    /**
     * Получает категорию по ключу
     * @param categoryKey ключ категории (например, "animals")
     * @return CategoryData или null, если не найдена
     */
    fun getCategoryByKey(categoryKey: String): CategoryData? {
        return getAllCategories().find { it.key == categoryKey }
    }
    
    /**
     * Получает подкатегории для категории
     * @param categoryKey ключ категории
     * @return список подкатегорий или пустой список
     */
    fun getSubcategories(categoryKey: String): List<SubcategoryData> {
        val category = getCategoryByKey(categoryKey)
        return category?.subcategories ?: emptyList()
    }
    
    /**
     * Получает подкатегорию по ключам
     * @param categoryKey ключ категории
     * @param subcategoryKey ключ подкатегории
     * @return SubcategoryData или null, если не найдена
     */
    fun getSubcategoryByKey(categoryKey: String, subcategoryKey: String): SubcategoryData? {
        val subcategories = getSubcategories(categoryKey)
        return subcategories.find { it.key == subcategoryKey }
    }
    
    /**
     * Получает карточки для категории или подкатегории
     * @param categoryKey ключ категории
     * @param subcategoryKey ключ подкатегории (опционально)
     * @return список карточек или пустой список
     */
    fun getCards(categoryKey: String, subcategoryKey: String? = null): List<CardModel> {
        val category = getCategoryByKey(categoryKey) ?: return emptyList()
        
        return if (subcategoryKey != null) {
            // Получить карточки из подкатегории
            val subcategory = getSubcategoryByKey(categoryKey, subcategoryKey)
            subcategory?.cards ?: emptyList()
        } else {
            // Получить карточки напрямую из категории (для категорий без подкатегорий)
            category.cards ?: emptyList()
        }
    }
    
    /**
     * Получает название категории на указанном языке
     * @param category объект CategoryData
     * @param languageCode код языка (ru, en, es, etc.)
     * @return название категории на указанном языке
     */
    fun getCategoryName(category: CategoryData, languageCode: String): String {
        return category.translations[languageCode] ?: category.translations["ru"] ?: category.key
    }
    
    /**
     * Получает название подкатегории на указанном языке
     * @param subcategory объект SubcategoryData
     * @param languageCode код языка (ru, en, es, etc.)
     * @return название подкатегории на указанном языке
     */
    fun getSubcategoryName(subcategory: SubcategoryData, languageCode: String): String {
        return subcategory.translations[languageCode] ?: subcategory.translations["ru"] ?: subcategory.key
    }
    
    /**
     * Получает перевод карточки на указанном языке
     * @param card объект CardModel
     * @param languageCode код языка (ru, en, es, etc.)
     * @return перевод карточки на указанном языке
     */
    fun getCardTranslation(card: CardModel, languageCode: String): String {
        return card.translations[languageCode] ?: card.translations["ru"] ?: card.id
    }
    
    /**
     * Загружает JSON файл из assets
     * @param fileName имя файла в папке assets
     * @return содержимое файла как строка
     */
    private fun loadJsonFromAssets(fileName: String): String {
        return context.assets.open(fileName).bufferedReader().use { it.readText() }
    }
}
