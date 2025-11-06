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
    
    // Состояния автокарусели
    private val _isCarouselPlaying = MutableStateFlow(false)
    val isCarouselPlaying: StateFlow<Boolean> = _isCarouselPlaying.asStateFlow()
    
    private val _selectedCarouselLanguages = MutableStateFlow<List<String>>(listOf("ru"))
    val selectedCarouselLanguages: StateFlow<List<String>> = _selectedCarouselLanguages.asStateFlow()
    
    private var carouselJob: kotlinx.coroutines.Job? = null
    
    init {
        loadSettings()
        loadAllCategories()
        initializeTTS()
        loadCarouselSettings()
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
     * Загружает настройки карусели из SharedPreferences
     */
    private fun loadCarouselSettings() {
        val savedCarouselLanguages = prefs.getStringSet("carousel_languages", null)
        if (savedCarouselLanguages != null && savedCarouselLanguages.isNotEmpty()) {
            _selectedCarouselLanguages.value = savedCarouselLanguages.toList()
        } else {
            // По умолчанию первый язык из selectedCardLanguages
            // Если selectedCardLanguages еще не загружены, используем "ru"
            val firstLang = if (_selectedCardLanguages.value.isNotEmpty()) {
                _selectedCardLanguages.value.first()
            } else {
                "ru"
            }
            _selectedCarouselLanguages.value = listOf(firstLang)
        }
    }
    
    /**
     * Сохраняет настройки карусели в SharedPreferences
     */
    fun saveCarouselSettings() {
        prefs.edit()
            .putStringSet("carousel_languages", _selectedCarouselLanguages.value.toSet())
            .apply()
    }
    
    /**
     * Устанавливает языки для карусели
     */
    fun setCarouselLanguages(languages: List<String>) {
        _selectedCarouselLanguages.value = languages
        saveCarouselSettings()
    }
    
    /**
     * Переключает язык в карусели
     */
    fun toggleCarouselLanguage(languageCode: String) {
        val current = _selectedCarouselLanguages.value.toMutableList()
        val availableLanguages = _selectedCardLanguages.value
        
        if (!availableLanguages.contains(languageCode)) {
            return // Нельзя выбрать язык, которого нет в selectedCardLanguages
        }
        
        if (current.contains(languageCode)) {
            // Удаляем язык (но минимум 1 должен остаться)
            if (current.size > 1) {
                current.remove(languageCode)
            }
        } else {
            // Добавляем язык (максимум 3)
            if (current.size < 3) {
                current.add(languageCode)
            }
        }
        
        _selectedCarouselLanguages.value = current
        saveCarouselSettings()
    }
    
    /**
     * Устанавливает язык интерфейса
     */
    fun setInterfaceLanguage(languageCode: String) {
        _interfaceLanguage.value = languageCode
        saveSettings()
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
    fun initializeTTS() {
        textToSpeech = TextToSpeech(getApplication()) { status ->
            if (status == TextToSpeech.SUCCESS) {
                val result = textToSpeech?.setLanguage(Locale("ru", "RU"))
                val isReady = result != TextToSpeech.LANG_MISSING_DATA && 
                            result != TextToSpeech.LANG_NOT_SUPPORTED
                _isTtsReady.value = isReady
                
                // Если язык не поддерживается, пробуем установить английский как запасной
                if (!isReady) {
                    val fallbackResult = textToSpeech?.setLanguage(Locale.ENGLISH)
                    _isTtsReady.value = fallbackResult != TextToSpeech.LANG_MISSING_DATA && 
                                fallbackResult != TextToSpeech.LANG_NOT_SUPPORTED
                }
            } else {
                _isTtsReady.value = false
                android.util.Log.e("CardViewModel", "TTS initialization failed with status: $status")
            }
        }
    }
    
    /**
     * Проверяет, поддерживается ли язык на устройстве
     * @param locale Locale для проверки
     * @return true если язык поддерживается, false иначе
     */
    private fun isLanguageSupported(locale: Locale): Boolean {
        return textToSpeech?.let { tts ->
            val result = tts.isLanguageAvailable(locale)
            result == TextToSpeech.LANG_AVAILABLE || 
            result == TextToSpeech.LANG_COUNTRY_AVAILABLE ||
            result == TextToSpeech.LANG_COUNTRY_VAR_AVAILABLE
        } ?: false
    }
    
    /**
     * Находит поддерживаемый язык из списка приоритетов
     * @param languageCode предпочитаемый код языка
     * @return Locale поддерживаемого языка или null
     */
    private fun findSupportedLanguage(languageCode: String): Locale? {
        val locale = getLocaleForLanguage(languageCode)
        
        // Проверяем предпочитаемый язык
        if (isLanguageSupported(locale)) {
            return locale
        }
        
        // Пробуем варианты для того же языка (например, ru-RU, ru, потом en)
        val fallbackLocales = when (languageCode) {
            "ru" -> listOf(
                Locale("ru", "RU"),
                Locale("ru"),
                Locale.ENGLISH,
                Locale.getDefault()
            )
            "es", "es-MX" -> listOf(
                Locale("es", "ES"),
                Locale("es", "MX"),
                Locale("es"),
                Locale.ENGLISH,
                Locale.getDefault()
            )
            else -> listOf(
                locale,
                Locale.ENGLISH,
                Locale.getDefault()
            )
        }
        
        // Ищем первый поддерживаемый язык
        for (fallbackLocale in fallbackLocales) {
            if (isLanguageSupported(fallbackLocale)) {
                android.util.Log.d("CardViewModel", "Using fallback language: ${fallbackLocale} for requested: $languageCode")
                return fallbackLocale
            }
        }
        
        return null
    }
    
    /**
     * Произносит текст на указанном языке
     * @param text текст для озвучки
     * @param languageCode код языка ("ru", "en", "es", etc.)
     * @param utteranceId уникальный ID для отслеживания завершения (опционально)
     */
    fun speakText(text: String, languageCode: String, utteranceId: String? = null) {
        if (text.isEmpty()) {
            android.util.Log.w("CardViewModel", "speakText called with empty text")
            return
        }
        
        // Проверяем, что TTS инициализирован
        if (textToSpeech == null) {
            android.util.Log.e("CardViewModel", "TTS is null, reinitializing...")
            initializeTTS()
            // Ждем немного для инициализации (асинхронная операция)
            return
        }
        
        // Если TTS не готов, пробуем переинициализировать
        if (!_isTtsReady.value) {
            android.util.Log.w("CardViewModel", "TTS not ready, attempting to reinitialize...")
            initializeTTS()
        }
        
        try {
            // Находим поддерживаемый язык
            val supportedLocale = findSupportedLanguage(languageCode)
            
            if (supportedLocale == null) {
                android.util.Log.e("CardViewModel", "No supported language found for $languageCode, text: $text")
                return
            }
            
            // Устанавливаем язык
            val setLanguageResult = textToSpeech?.setLanguage(supportedLocale)
            
            if (setLanguageResult == TextToSpeech.LANG_MISSING_DATA || 
                setLanguageResult == TextToSpeech.LANG_NOT_SUPPORTED) {
                android.util.Log.w("CardViewModel", "Language $supportedLocale set failed, but trying anyway")
                // Все равно пробуем произнести (может сработать)
            }
            
            // Произносим текст
            val finalUtteranceId = utteranceId ?: "tts_utterance_id_${System.currentTimeMillis()}"
            val speakResult = textToSpeech?.speak(
                text,
                TextToSpeech.QUEUE_FLUSH,
                null,
                finalUtteranceId
            )
            
            if (speakResult == TextToSpeech.ERROR) {
                android.util.Log.e("CardViewModel", "TTS speak failed for text: $text, language: $languageCode, locale: $supportedLocale")
            } else {
                android.util.Log.d("CardViewModel", "TTS speaking: $text (requested: $languageCode, using: $supportedLocale)")
            }
        } catch (e: Exception) {
            android.util.Log.e("CardViewModel", "Error in speakText: ${e.message}", e)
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
     * Запускает автокарусель
     */
    fun startCarousel() {
        if (_isCarouselPlaying.value) {
            return // Уже запущена
        }
        
        if (_cards.value.isEmpty()) {
            return // Нет карточек
        }
        
        if (_selectedCarouselLanguages.value.isEmpty()) {
            return // Нет выбранных языков
        }
        
        _isCarouselPlaying.value = true
        _currentCardIndex.value = 0
        
        carouselJob = viewModelScope.launch {
            while (_isCarouselPlaying.value && _cards.value.isNotEmpty()) {
                val currentCard = _cards.value.getOrNull(_currentCardIndex.value)
                
                if (currentCard != null) {
                    // Озвучиваем карточку на всех выбранных языках
                    for (languageCode in _selectedCarouselLanguages.value) {
                        if (!_isCarouselPlaying.value) break // Остановка карусели
                        
                        val translation = currentCard.translations[languageCode]
                        if (!translation.isNullOrEmpty()) {
                            // Озвучиваем текст с уникальным ID
                            val utteranceId = "carousel_${_currentCardIndex.value}_${languageCode}_${System.currentTimeMillis()}"
                            speakText(translation, languageCode, utteranceId)
                            
                            // Ждем завершения озвучки (примерно 2-3 секунды на слово)
                            // Используем более точную оценку времени
                            val estimatedDuration = (translation.length * 150L).coerceAtLeast(1500L).coerceAtMost(5000L)
                            kotlinx.coroutines.delay(estimatedDuration)
                            
                            // Дополнительная задержка между языками
                            kotlinx.coroutines.delay(300)
                        }
                    }
                    
                    // Задержка перед переходом к следующей карточке
                    kotlinx.coroutines.delay(800)
                    
                    // Переход к следующей карточке
                    if (_isCarouselPlaying.value) {
                        if (_currentCardIndex.value < _cards.value.size - 1) {
                            _currentCardIndex.value++
                        } else {
                            // Дошли до конца - останавливаем карусель
                            stopCarousel()
                            break
                        }
                    }
                } else {
                    break
                }
            }
        }
    }
    
    /**
     * Останавливает автокарусель
     */
    fun stopCarousel() {
        _isCarouselPlaying.value = false
        carouselJob?.cancel()
        carouselJob = null
        textToSpeech?.stop()
    }
    
    /**
     * Очистка ресурсов при уничтожении ViewModel
     */
    override fun onCleared() {
        super.onCleared()
        stopCarousel()
        textToSpeech?.stop()
        textToSpeech?.shutdown()
        mediaPlayer?.release()
    }
}
