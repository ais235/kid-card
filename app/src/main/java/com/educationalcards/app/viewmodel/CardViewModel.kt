package com.educationalcards.app.viewmodel

import android.app.Application
import android.media.MediaPlayer
import android.speech.tts.TextToSpeech
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.educationalcards.app.data.CardModel
import com.educationalcards.app.data.CardRepository
import com.educationalcards.app.data.CategoryData
import kotlinx.coroutines.launch
import java.util.Locale

/**
 * ViewModel для управления состоянием приложения
 * Использует паттерн MVVM для разделения логики и UI
 */
class CardViewModel(application: Application) : AndroidViewModel(application) {
    
    private val repository = CardRepository(application.applicationContext)
    private var textToSpeech: TextToSpeech? = null
    private var mediaPlayer: MediaPlayer? = null
    
    // Состояние для списка категорий
    var categories by mutableStateOf<List<CategoryData>>(emptyList())
        private set
    
    // Состояние для текущей категории
    var currentCategory by mutableStateOf<CategoryData?>(null)
        private set
    
    // Состояние для карточек текущей категории
    var cards by mutableStateOf<List<CardModel>>(emptyList())
        private set
    
    // Индекс текущей карточки
    var currentCardIndex by mutableStateOf(0)
        private set
    
    // Состояние инициализации TTS
    var isTtsReady by mutableStateOf(false)
        private set
    
    init {
        loadCategories()
        initializeTTS()
    }
    
    /**
     * Загружает все категории из репозитория
     */
    private fun loadCategories() {
        viewModelScope.launch {
            categories = repository.getAllCategories()
        }
    }
    
    /**
     * Инициализирует TextToSpeech для озвучки слов
     */
    private fun initializeTTS() {
        textToSpeech = TextToSpeech(getApplication()) { status ->
            if (status == TextToSpeech.SUCCESS) {
                val result = textToSpeech?.setLanguage(Locale("ru", "RU"))
                isTtsReady = result != TextToSpeech.LANG_MISSING_DATA && 
                            result != TextToSpeech.LANG_NOT_SUPPORTED
            }
        }
    }
    
    /**
     * Устанавливает текущую категорию и загружает её карточки
     * @param category категория для отображения
     */
    fun selectCategory(category: CategoryData) {
        currentCategory = category
        cards = category.cards
        currentCardIndex = 0
    }
    
    /**
     * Произносит название текущей карточки
     */
    fun speakCurrentCard() {
        if (isTtsReady && cards.isNotEmpty() && currentCardIndex < cards.size) {
            val card = cards[currentCardIndex]
            textToSpeech?.speak(
                card.name,
                TextToSpeech.QUEUE_FLUSH,
                null,
                null
            )
        }
    }
    
    /**
     * Произносит слово на указанном языке
     * @param text текст для озвучки
     * @param language код языка ("ru", "en", "es")
     */
    fun speakText(text: String, language: String) {
        if (isTtsReady && text.isNotEmpty()) {
            val locale = when (language) {
                "ru" -> Locale("ru", "RU")
                "en" -> Locale("en", "US")
                "es" -> Locale("es", "ES")
                else -> Locale("ru", "RU")
            }
            textToSpeech?.language = locale
            textToSpeech?.speak(
                text,
                TextToSpeech.QUEUE_FLUSH,
                null,
                null
            )
        }
    }
    
    /**
     * Переходит к следующей карточке
     */
    fun nextCard() {
        if (cards.isNotEmpty()) {
            currentCardIndex = (currentCardIndex + 1) % cards.size
        }
    }
    
    /**
     * Переходит к предыдущей карточке
     */
    fun previousCard() {
        if (cards.isNotEmpty()) {
            currentCardIndex = if (currentCardIndex == 0) {
                cards.size - 1
            } else {
                currentCardIndex - 1
            }
        }
    }
    
    /**
     * Получает текущую карточку
     */
    fun getCurrentCard(): CardModel? {
        return if (cards.isNotEmpty() && currentCardIndex < cards.size) {
            cards[currentCardIndex]
        } else {
            null
        }
    }
    
    /**
     * Воспроизводит звук животного из assets
     * @param card карточка со звуковым файлом
     */
    fun playAnimalSound(card: CardModel) {
        card.sound?.let { soundFile ->
            try {
                // Останавливаем предыдущий звук если играет
                mediaPlayer?.release()
                
                // Создаем новый MediaPlayer
                mediaPlayer = MediaPlayer()
                
                // Загружаем файл из assets
                val assetFileDescriptor = getApplication<Application>()
                    .assets.openFd("sounds/$soundFile")
                
                mediaPlayer?.setDataSource(
                    assetFileDescriptor.fileDescriptor,
                    assetFileDescriptor.startOffset,
                    assetFileDescriptor.length
                )
                
                assetFileDescriptor.close()
                
                // Подготавливаем и воспроизводим
                mediaPlayer?.prepare()
                mediaPlayer?.start()
                
                // Освобождаем ресурсы после воспроизведения
                mediaPlayer?.setOnCompletionListener {
                    it.release()
                }
            } catch (e: Exception) {
                // Если файл не найден или ошибка воспроизведения
                e.printStackTrace()
            }
        }
    }
    
    /**
     * Очистка ресурсов при уничтожении ViewModel
     */
    override fun onCleared() {
        super.onCleared()
        textToSpeech?.stop()
        textToSpeech?.shutdown()
        mediaPlayer?.release()
    }
}

