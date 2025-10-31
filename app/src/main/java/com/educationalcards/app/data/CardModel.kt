package com.educationalcards.app.data

/**
 * Модель карточки для отображения
 * @param name название на русском языке
 * @param image имя файла изображения (должен быть в assets/images/)
 * @param sound имя файла звука (для будущих расширений)
 * @param en название на английском
 * @param es название на испанском
 */
data class CardModel(
    val name: String,
    val image: String,
    val sound: String? = null,
    val en: String? = null,
    val es: String? = null
)

/**
 * Модель категории карточек
 * @param category название категории (например, "animals", "food")
 * @param displayName отображаемое название категории (например, "Животные")
 * @param cards список карточек в категории
 */
data class CategoryData(
    val category: String,
    val displayName: String,
    val cards: List<CardModel>
)

/**
 * Корневая модель для JSON файла
 */
data class CardsData(
    val animals: List<CardModel>? = null,
    val food: List<CardModel>? = null,
    val furniture: List<CardModel>? = null,
    val transport: List<CardModel>? = null,
    val toys: List<CardModel>? = null
)

