package com.educationalcards.app.ui

import androidx.compose.animation.*
import androidx.compose.animation.core.tween
import androidx.compose.foundation.gestures.detectHorizontalDragGestures
import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material.icons.filled.VolumeUp
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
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
    var isAnimating by remember { mutableStateOf(false) }
    val coroutineScope = rememberCoroutineScope()
    
    // Правильная обработка subcategoryKey: "null" -> null
    val actualSubcategoryKey = if (subcategoryKey == "null") null else subcategoryKey
    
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
            Text("Карточки не найдены")
        }
        return
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Text(currentCard?.translations?.get("ru") ?: "Карточка")
                },
                navigationIcon = {
                    IconButton(onClick = { navController.popBackStack() }) {
                        Icon(Icons.Default.ArrowBack, contentDescription = "Назад")
                    }
                },
                actions = {
                    // Кнопка для воспроизведения дополнительного звука (если есть)
                    currentCard?.sound?.let {
                        IconButton(onClick = { viewModel.playAnimalSound(currentCard) }) {
                            Icon(Icons.Default.VolumeUp, contentDescription = "Воспроизвести звук")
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
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(16.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.SpaceEvenly
            ) {
                // Изображение карточки
                AnimatedVisibility(
                    visible = !isAnimating,
                    enter = fadeIn(animationSpec = tween(200)),
                    exit = fadeOut(animationSpec = tween(150))
                ) {
                    currentCard?.let { card ->
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            AsyncImage(
                                model = "file:///android_asset/${card.image}",
                                contentDescription = card.translations["ru"],
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .weight(1f, fill = false)
                                    .padding(bottom = 32.dp)
                            )
                            
                            // Кнопки с переводами на выбранных языках
                            selectedLanguages.forEach { languageCode ->
                                val translation = card.translations[languageCode] ?: ""
                                if (translation.isNotEmpty()) {
                                    Button(
                                        onClick = { viewModel.speakText(translation, languageCode) },
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .padding(vertical = 4.dp)
                                    ) {
                                        Icon(
                                            Icons.Default.VolumeUp,
                                            contentDescription = "Озвучить",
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
                
                // Индикаторы прогресса (точки)
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(top = 16.dp),
                    horizontalArrangement = Arrangement.Center
                ) {
                    cards.indices.forEach { index ->
                        val isActive = index == safeCardIndex
                        Box(
                            modifier = Modifier
                                .size(if (isActive) 12.dp else 8.dp)
                                .padding(horizontal = 4.dp)
                        ) {
                            Surface(
                                shape = MaterialTheme.shapes.small,
                                color = if (isActive) {
                                    MaterialTheme.colorScheme.primary
                                } else {
                                    MaterialTheme.colorScheme.surfaceVariant
                                },
                                modifier = Modifier.fillMaxSize()
                            ) {}
                        }
                    }
                }
                
                // Подсказка о свайпе
                Text(
                    text = "◄ Свайп ►",
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.padding(top = 8.dp)
                )
            }
        }
    }
}

