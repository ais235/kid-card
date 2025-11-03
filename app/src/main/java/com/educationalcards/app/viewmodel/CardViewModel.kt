package com.educationalcards.app.viewmodel

import android.app.Application
import android.content.Context
import android.content.SharedPreferences
import android.media.MediaPlayer
import android.speech.tts.TextToSpeech
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.educationalcards.app.data.*
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import java.util.Locale

/**
 * ViewModel для управления состоянием приложения (версия 2.0)
 * Использует паттерн MVVM для разделения логики и UI
 */
class CardViewModel(application: Application) : AndroidViewModel(application) {
    
    private val repository = CardRepository(application.applicationContext)
    private val prefs: SharedPreferences = application.getSharedPreferences(
        "app_settings",
        Context.MODE_PRIVATE
    )
    
    private var textToSpeech: TextToSpeech? = null
    private var mediaPlayer: MediaPlayer? = null
    
    // Состояния приложения
    private val _categories = MutableStateFlow<List<CategoryData>>(emptyList())
    val categories: StateFlow<List<CategoryData>> = _categories.asStateFlow()
    
    private val _currentCategory = MutableStateFlow<CategoryData?>(null)
    val currentCategory: StateFlow<CategoryData?> = _currentCategory.asStateFlow()
    
    private val _currentSubcategory = MutableStateFlow<SubcategoryData?>(null)
    val currentSubcategory: StateFlow<SubcategoryData?> = _currentSubcategory.asStateFlow()
    
    private val _cards = MutableStateFlow<List<CardModel>>(emptyList())
    val cards: StateFlow<List<CardModel>> = _cards.asStateFlow()
    
    private val _currentCardIndex = MutableStateFlow(0)
    val currentCardIndex: StateFlow<Int> = _currentCardIndex.asStateFlow()
    
    private val _availableLanguages = MutableStateFlow<List<Language>>(emptyList())
    val availableLanguages: StateFlow<List<Language>> = _availableLanguages.asStateFlow()
    
    private val _selectedCardLanguages = MutableStateFlow<List<String>>(listOf("ru", "en", "es"))
    val selectedCardLanguages: StateFlow<List<String>> = _selectedCardLanguages.asStateFlow()
    
    private val _interfaceLanguage = MutableStateFlow("ru")
    val interfaceLanguage: StateFlow<String> = _interfaceLanguage.asStateFlow()
    
    private val _isTtsReady = MutableStateFlow(false)
    val isTtsReady: StateFlow<Boolean> = _isTtsReady.asStateFlow()
    
    init {
        loadSettings()
        loadAllCategories()
        initializeTTS()
    }
    
    /**
     * Загружает настройки из SharedPreferences
     */
    private fun loadSettings() {
        val savedLanguages = prefs.getStringSet("selected_languages", null)
        if (savedLanguages != null && savedLanguages.size == 3) {
            _selectedCardLanguages.value = savedLanguages.toList()
        }
        
        val interfaceLang = prefs.getString("interface_language", "ru") ?: "ru"
        _interfaceLanguage.value = interfaceLang
    }
    
    /**
     * Сохраняет настройки в SharedPreferences
     */
    fun saveSettings() {
        prefs.edit()
            .putStringSet("selected_languages", _selectedCardLanguages.value.toSet())
            .putString("interface_language", _interfaceLanguage.value)
            .apply()
    }
    
    /**
     * Загружает все категории и настройки из репозитория
     */
    fun loadAllCategories() {
        viewModelScope.launch {
            _categories.value = repository.getAllCategories()
            val settings = repository.getSettings()
            _availableLanguages.value = settings.availableLanguages
        }
    }
    
    /**
     * Загружает категорию по ключу
     */
    fun loadCategory(categoryKey: String) {
        viewModelScope.launch {
            _currentCategory.value = repository.getCategoryByKey(categoryKey)
        }
    }
    
    /**
     * Загружает карточки для категории или подкатегории
     */
    fun loadCards(categoryKey: String, subcategoryKey: String?) {
        viewModelScope.launch {
            _currentCategory.value = repository.getCategoryByKey(categoryKey)
            
            // Конвертируем строку "null" в null
            val actualSubcategoryKey = if (subcategoryKey == "null" || subcategoryKey == null) null else subcategoryKey
            
            if (actualSubcategoryKey != null) {
                _currentSubcategory.value = repository.getSubcategoryByKey(categoryKey, actualSubcategoryKey)
            } else {
                _currentSubcategory.value = null
            }
            
            // Передаём правильный null в repository
            val loadedCards = repository.getCards(categoryKey, actualSubcategoryKey)
            _cards.value = loadedCards
            
            // Устанавливаем индекс только если он валидный
            if (loadedCards.isNotEmpty() && _currentCardIndex.value >= loadedCards.size) {
                _currentCardIndex.value = 0
            }
        }
    }
    
    /**
     * Загружает карточки и устанавливает индекс
     */
    fun loadCardsAndSetIndex(categoryKey: String, subcategoryKey: String?, cardIndex: Int) {
        viewModelScope.launch {
            _currentCategory.value = repository.getCategoryByKey(categoryKey)
            
            // Конвертируем строку "null" в null
            val actualSubcategoryKey = if (subcategoryKey == "null" || subcategoryKey == null) null else subcategoryKey
            
            if (actualSubcategoryKey != null) {
                _currentSubcategory.value = repository.getSubcategoryByKey(categoryKey, actualSubcategoryKey)
            } else {
                _currentSubcategory.value = null
            }
            
            // Загружаем карточки
            val loadedCards = repository.getCards(categoryKey, actualSubcategoryKey)
            _cards.value = loadedCards
            
            // Устанавливаем индекс после загрузки карточек
            val safeIndex = if (loadedCards.isNotEmpty()) {
                cardIndex.coerceIn(0, loadedCards.size - 1)
            } else {
                0
            }
            _currentCardIndex.value = safeIndex
        }
    }
    
    /**
     * Инициализирует TextToSpeech для озвучки слов
     */
    private fun initializeTTS() {
        textToSpeech = TextToSpeech(getApplication()) { status ->
            if (status == TextToSpeech.SUCCESS) {
                val result = textToSpeech?.setLanguage(Locale("ru", "RU"))
                _isTtsReady.value = result != TextToSpeech.LANG_MISSING_DATA && 
                            result != TextToSpeech.LANG_NOT_SUPPORTED
            }
        }
    }
    
    /**
     * Произносит текст на указанном языке
     * @param text текст для озвучки
     * @param languageCode код языка ("ru", "en", "es", etc.)
     */
    fun speakText(text: String, languageCode: String) {
        if (_isTtsReady.value && text.isNotEmpty()) {
            val locale = getLocaleForLanguage(languageCode)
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
     * Получает Locale для кода языка
     */
    private fun getLocaleForLanguage(languageCode: String): Locale {
        return when (languageCode) {
            "ru" -> Locale("ru", "RU")
            "en" -> Locale("en", "US")
            "es" -> Locale("es", "ES")
            "es-MX" -> Locale("es", "MX")
            "fr" -> Locale("fr", "FR")
            "de" -> Locale("de", "DE")
            "it" -> Locale("it", "IT")
            "tr" -> Locale("tr", "TR")
            "ar" -> Locale("ar", "SA")
            "he" -> Locale("he", "IL")
            "hy" -> Locale("hy", "AM")
            "ka" -> Locale("ka", "GE")
            "pt" -> Locale("pt", "BR")
            "pl" -> Locale("pl", "PL")
            "cs" -> Locale("cs", "CZ")
            "sr" -> Locale("sr", "RS")
            "kk" -> Locale("kk", "KZ")
            else -> Locale("ru", "RU")
        }
    }
    
    /**
     * Переключает выбор языка для карточек
     */
    fun toggleLanguage(languageCode: String) {
        val current = _selectedCardLanguages.value.toMutableList()
        
        if (current.contains(languageCode)) {
            // Удаляем язык
            current.remove(languageCode)
        } else if (current.size < 3) {
            // Добавляем язык (максимум 3)
            current.add(languageCode)
        }
        
        _selectedCardLanguages.value = current
    }
    
    /**
     * Устанавливает язык интерфейса
     */
    fun setInterfaceLanguage(languageCode: String) {
        _interfaceLanguage.value = languageCode
    }
    
    /**
     * Переходит к следующей карточке
     */
    fun nextCard() {
        if (_cards.value.isNotEmpty()) {
            _currentCardIndex.value = (_currentCardIndex.value + 1) % _cards.value.size
        }
    }
    
    /**
     * Переходит к предыдущей карточке
     */
    fun previousCard() {
        if (_cards.value.isNotEmpty()) {
            _currentCardIndex.value = if (_currentCardIndex.value == 0) {
                _cards.value.size - 1
            } else {
                _currentCardIndex.value - 1
            }
        }
    }
    
    /**
     * Устанавливает текущий индекс карточки
     */
    fun setCurrentCardIndex(index: Int) {
        if (index in _cards.value.indices) {
            _currentCardIndex.value = index
        }
    }
    
    /**
     * Воспроизводит звук из карточки (например, звук животного)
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
                    .assets.openFd(soundFile)
                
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
