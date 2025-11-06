package com.educationalcards.app.ui

import androidx.compose.animation.*
import androidx.compose.animation.core.tween
import androidx.compose.foundation.gestures.detectHorizontalDragGestures
import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material.icons.filled.ArrowForward
import androidx.compose.material.icons.filled.ArrowBack as ArrowBackIcon
import androidx.compose.material.icons.filled.VolumeUp
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.shadow
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.background
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalSoftwareKeyboardController
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.activity.compose.BackHandler
import androidx.navigation.NavController
import com.educationalcards.app.data.InterfaceStrings
import coil.compose.AsyncImage
import com.educationalcards.app.viewmodel.CardViewModel
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

/**
 * Экран полноэкранного просмотра карточки
 * Позволяет свайпать влево/вправо для переключения между карточками
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CardDetailScreen(
    categoryKey: String,
    subcategoryKey: String?,
    cardIndex: Int,
    viewModel: CardViewModel,
    navController: NavController
) {
    val cards by viewModel.cards.collectAsState()
    val currentCardIndex by viewModel.currentCardIndex.collectAsState()
    val selectedLanguages by viewModel.selectedCardLanguages.collectAsState()
    val isCarouselPlaying by viewModel.isCarouselPlaying.collectAsState()
    var isAnimating by remember { mutableStateOf(false) }
    val coroutineScope = rememberCoroutineScope()
    
    // Правильная обработка subcategoryKey: "null" -> null
    val actualSubcategoryKey = if (subcategoryKey == "null") null else subcategoryKey
    
    // Обработка системной кнопки "Назад"
    BackHandler(enabled = true) {
        if (isCarouselPlaying) {
            viewModel.stopCarousel()
        }
        navController.popBackStack()
    }
    
    // Загрузить карточки и установить индекс при запуске экрана
    LaunchedEffect(categoryKey, actualSubcategoryKey, cardIndex) {
        viewModel.loadCardsAndSetIndex(categoryKey, actualSubcategoryKey, cardIndex)
    }
    
    // Сброс индекса при выходе из экрана
    DisposableEffect(Unit) {
        onDispose {
            viewModel.setCurrentCardIndex(0)
        }
    }
    
    // Проверка корректности индекса
    val safeCardIndex = if (cards.isNotEmpty() && currentCardIndex < cards.size) {
        currentCardIndex
    } else {
        0
    }
    
    val currentCard = cards.getOrNull(safeCardIndex)
    
    // Если карточек нет, показываем сообщение
    if (cards.isEmpty()) {
        Box(
            modifier = Modifier.fillMaxSize(),
            contentAlignment = Alignment.Center
        ) {
            val interfaceLanguage = viewModel.interfaceLanguage.value
            Text(InterfaceStrings.getString("cards_not_found", interfaceLanguage))
        }
        return
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    val interfaceLanguage = viewModel.interfaceLanguage.value
                    Text(currentCard?.translations?.get(interfaceLanguage) 
                        ?: currentCard?.translations?.get("ru") 
                        ?: InterfaceStrings.getString("card", interfaceLanguage))
                },
                navigationIcon = {
                    IconButton(onClick = { 
                        viewModel.stopCarousel()
                        navController.popBackStack() 
                    }) {
                        val interfaceLanguage = viewModel.interfaceLanguage.value
                        Icon(Icons.Default.ArrowBack, contentDescription = InterfaceStrings.getString("back", interfaceLanguage))
                    }
                },
                actions = {
                    // Кнопка для воспроизведения дополнительного звука (если есть)
                    currentCard?.sound?.let {
                        val interfaceLanguage = viewModel.interfaceLanguage.value
                        IconButton(onClick = { viewModel.playAnimalSound(currentCard) }) {
                            Icon(Icons.Default.VolumeUp, contentDescription = InterfaceStrings.getString("sound", interfaceLanguage))
                        }
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        }
    ) { paddingValues ->
        val configuration = LocalConfiguration.current
        val isLandscape = configuration.screenWidthDp > configuration.screenHeightDp
        
        Box(
            modifier = Modifier
                .fillMaxSize()
                .padding(paddingValues)
                .pointerInput(Unit) {
                    detectHorizontalDragGestures { change, dragAmount ->
                        change.consume()
                        
                        if (!isAnimating && kotlin.math.abs(dragAmount) > 50) {
                            isAnimating = true
                            
                            if (dragAmount < 0) {
                                // Свайп влево - следующая карточка
                                viewModel.nextCard()
                            } else {
                                // Свайп вправо - предыдущая карточка
                                viewModel.previousCard()
                            }
                            
                            // Сброс анимации через 400мс
                            coroutineScope.launch {
                                delay(400)
                                isAnimating = false
                            }
                        }
                    }
                }
        ) {
            // Используем Crossfade для плавной анимации без пустого экрана
            Crossfade(
                targetState = safeCardIndex,
                animationSpec = tween(300),
                label = "card_transition"
            ) { targetIndex ->
                val targetCard = cards.getOrNull(targetIndex)
                
                if (isLandscape) {
                    // Горизонтальная ориентация: картинка слева, кнопки справа
                    Row(
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(16.dp),
                        horizontalArrangement = Arrangement.spacedBy(24.dp)
                    ) {
                        // Левая часть: изображение
                        Box(
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight(),
                            contentAlignment = Alignment.Center
                        ) {
                            targetCard?.let { card ->
                                val interfaceLanguage = viewModel.interfaceLanguage.value
                                AsyncImage(
                                    model = "file:///android_asset/${card.image}",
                                    contentDescription = card.translations[interfaceLanguage]
                                        ?: card.translations["ru"]
                                        ?: card.id,
                                    modifier = Modifier.fillMaxSize(),
                                    contentScale = ContentScale.Fit
                                )
                            }
                        }
                        
                        // Правая часть: кнопки озвучки
                        Column(
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight(),
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.Center
                        ) {
                            targetCard?.let { card ->
                                selectedLanguages.forEach { languageCode ->
                                    val translation = card.translations[languageCode] ?: ""
                                    if (translation.isNotEmpty()) {
                                        Button(
                                            onClick = { viewModel.speakText(translation, languageCode) },
                                            modifier = Modifier
                                                .fillMaxWidth()
                                                .padding(vertical = 8.dp)
                                        ) {
                                            Icon(
                                                Icons.Default.VolumeUp,
                                                contentDescription = InterfaceStrings.getString("speak_text", viewModel.interfaceLanguage.value),
                                                modifier = Modifier.padding(end = 8.dp)
                                            )
                                            Text(
                                                text = translation,
                                                style = MaterialTheme.typography.titleLarge
                                            )
                                        }
                                    }
                                }
                            }
                        }
                    }
                } else {
                    // Вертикальная ориентация: стандартный layout
                    Column(
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(16.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(16.dp)
                    ) {
                        targetCard?.let { card ->
                            // Контейнер для изображения с фиксированным весом
                            Box(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .weight(0.55f) // Немного уменьшено с 60% до 55%
                                    .padding(bottom = 12.dp),
                                contentAlignment = Alignment.Center
                            ) {
                                val interfaceLanguage = viewModel.interfaceLanguage.value
                                AsyncImage(
                                    model = "file:///android_asset/${card.image}",
                                    contentDescription = card.translations[interfaceLanguage]
                                        ?: card.translations["ru"]
                                        ?: card.id,
                                    modifier = Modifier.fillMaxSize(),
                                    contentScale = ContentScale.Fit // Сохраняем пропорции, помещаем в доступное пространство
                                )
                            }
                            
                            // Кнопки с переводами на выбранных языках
                            Column(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .weight(0.45f, fill = false), // Увеличено с 40% до 45% для кнопок
                                horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.spacedBy(6.dp) // Уменьшено для экономии места
                            ) {
                                selectedLanguages.forEach { languageCode ->
                                    val translation = card.translations[languageCode] ?: ""
                                    if (translation.isNotEmpty()) {
                                        Button(
                                            onClick = { viewModel.speakText(translation, languageCode) },
                                            modifier = Modifier
                                                .fillMaxWidth()
                                                .height(52.dp), // Фиксированная высота для экономии места
                                            contentPadding = PaddingValues(horizontal = 16.dp, vertical = 8.dp)
                                        ) {
                                            Icon(
                                                Icons.Default.VolumeUp,
                                                contentDescription = InterfaceStrings.getString("speak_text", viewModel.interfaceLanguage.value),
                                                modifier = Modifier.padding(end = 8.dp)
                                            )
                                            Text(
                                                text = translation,
                                                style = MaterialTheme.typography.titleLarge
                                            )
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
            
            // Навигационные стрелки внизу с пагинацией между ними
            Surface(
                modifier = Modifier
                    .align(Alignment.BottomCenter)
                    .fillMaxWidth()
                    .padding(bottom = 16.dp),
                color = Color.Transparent
            ) {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(horizontal = 16.dp, vertical = 8.dp),
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    // Стрелка влево (предыдущая карточка) - детский стиль
                    Button(
                        onClick = {
                            if (!isAnimating && cards.isNotEmpty()) {
                                isAnimating = true
                                viewModel.previousCard()
                                coroutineScope.launch {
                                    delay(300)
                                    isAnimating = false
                                }
                            }
                        },
                        enabled = cards.isNotEmpty(),
                        modifier = Modifier.size(64.dp),
                        shape = CircleShape,
                        colors = ButtonDefaults.buttonColors(
                            containerColor = MaterialTheme.colorScheme.primary,
                            disabledContainerColor = MaterialTheme.colorScheme.surfaceVariant
                        ),
                        contentPadding = PaddingValues(0.dp) // Убираем внутренние отступы
                    ) {
                        Icon(
                            Icons.Default.ArrowBackIcon,
                            contentDescription = InterfaceStrings.getString("previous_card", viewModel.interfaceLanguage.value),
                            modifier = Modifier.size(56.dp), // Почти в размер кнопки (64dp - 8dp отступ)
                            tint = if (cards.isNotEmpty()) 
                                MaterialTheme.colorScheme.onPrimary
                            else 
                                MaterialTheme.colorScheme.onSurface.copy(alpha = 0.38f)
                        )
                    }
                    
                    // Пагинация между стрелками
                    Column(
                        modifier = Modifier
                            .weight(1f)
                            .padding(horizontal = 16.dp),
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        // Небольшой линейный прогресс-бар
                        Box(
                            modifier = Modifier
                                .fillMaxWidth(0.6f) // Ограничиваем ширину для компактности
                                .height(4.dp)
                                .background(
                                    color = MaterialTheme.colorScheme.surfaceVariant, // Серый фон для пустой части
                                    shape = RoundedCornerShape(2.dp)
                                )
                        ) {
                            // Заполненная часть прогресс-бара
                            Box(
                                modifier = Modifier
                                    .fillMaxWidth((safeCardIndex + 1).toFloat() / cards.size.toFloat())
                                    .fillMaxHeight()
                                    .background(
                                        color = MaterialTheme.colorScheme.primary, // Фиолетовый для заполненной части
                                        shape = RoundedCornerShape(2.dp)
                                    )
                            )
                        }
                        
                        // Текст пагинации под прогресс-баром
                        Text(
                            text = "${safeCardIndex + 1} / ${cards.size}",
                            style = MaterialTheme.typography.bodySmall.copy(
                                fontSize = 11.sp
                            ),
                            color = MaterialTheme.colorScheme.onSurface,
                            modifier = Modifier.padding(top = 4.dp)
                        )
                    }
                    
                    // Стрелка вправо (следующая карточка) - детский стиль
                    Button(
                        onClick = {
                            if (!isAnimating && cards.isNotEmpty()) {
                                isAnimating = true
                                viewModel.nextCard()
                                coroutineScope.launch {
                                    delay(300)
                                    isAnimating = false
                                }
                            }
                        },
                        enabled = cards.isNotEmpty(),
                        modifier = Modifier.size(64.dp),
                        shape = CircleShape,
                        colors = ButtonDefaults.buttonColors(
                            containerColor = MaterialTheme.colorScheme.primary,
                            disabledContainerColor = MaterialTheme.colorScheme.surfaceVariant
                        ),
                        contentPadding = PaddingValues(0.dp) // Убираем внутренние отступы
                    ) {
                        Icon(
                            Icons.Default.ArrowForward,
                            contentDescription = InterfaceStrings.getString("next_card", viewModel.interfaceLanguage.value),
                            modifier = Modifier.size(56.dp), // Почти в размер кнопки (64dp - 8dp отступ)
                            tint = if (cards.isNotEmpty()) 
                                MaterialTheme.colorScheme.onPrimary
                            else 
                                MaterialTheme.colorScheme.onSurface.copy(alpha = 0.38f)
                        )
                    }
                }
            }
        }
    }
}

