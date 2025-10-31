package com.educationalcards.app.data

import android.content.Context
import com.google.gson.Gson
import com.google.gson.reflect.TypeToken

/**
 * Репозиторий для работы с карточками
 * Читает данные из assets/cards.json
 */
class CardRepository(private val context: Context) {
    
    private val gson = Gson()
    
    /**
     * Получает все категории из JSON файла
     * @return список категорий с карточками
     */
    fun getAllCategories(): List<CategoryData> {
        val json = loadJsonFromAssets("cards.json")
        val cardsData = gson.fromJson(json, CardsData::class.java)
        
        val categories = mutableListOf<CategoryData>()
        
        // Маппинг названий категорий на русский язык
        val categoryNames = mapOf(
            "animals" to "Животные",
            "food" to "Еда",
            "furniture" to "Мебель",
            "transport" to "Транспорт",
            "toys" to "Игрушки"
        )
        
        cardsData.animals?.let {
            categories.add(CategoryData("animals", categoryNames["animals"] ?: "Животные", it))
        }
        cardsData.food?.let {
            categories.add(CategoryData("food", categoryNames["food"] ?: "Еда", it))
        }
        cardsData.furniture?.let {
            categories.add(CategoryData("furniture", categoryNames["furniture"] ?: "Мебель", it))
        }
        cardsData.transport?.let {
            categories.add(CategoryData("transport", categoryNames["transport"] ?: "Транспорт", it))
        }
        cardsData.toys?.let {
            categories.add(CategoryData("toys", categoryNames["toys"] ?: "Игрушки", it))
        }
        
        return categories
    }
    
    /**
     * Получает карточки по категории
     * @param category название категории
     * @return список карточек или пустой список, если категория не найдена
     */
    fun getCardsByCategory(category: String): List<CardModel> {
        val allCategories = getAllCategories()
        return allCategories.find { it.category == category }?.cards ?: emptyList()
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

