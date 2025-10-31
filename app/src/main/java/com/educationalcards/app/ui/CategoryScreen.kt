package com.educationalcards.app.ui

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectHorizontalDragGestures
import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.text.font.FontWeight
import androidx.lifecycle.viewmodel.compose.viewModel
import com.educationalcards.app.ui.components.CardItem
import com.educationalcards.app.data.CategoryData
import com.educationalcards.app.viewmodel.CardViewModel
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.ui.graphics.Color
import kotlinx.coroutines.delay
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

/**
 * Экран отображения карточек выбранной категории
 * Поддерживает свайпы влево/вправо для навигации
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CategoryScreen(
    category: CategoryData,
    onBackClick: () -> Unit,
    viewModel: CardViewModel = viewModel()
) {
    // Устанавливаем категорию при первом отображении
    LaunchedEffect(category) {
        viewModel.selectCategory(category)
    }
    
    val currentCard = viewModel.getCurrentCard()
    val cards = viewModel.cards
    
    // Отслеживаем текущий индекс карточки
    // Используем LaunchedEffect для обновления при изменении cards
    var currentIndex by remember { mutableStateOf(0) }
    LaunchedEffect(cards, currentCard) {
        if (cards.isNotEmpty() && currentCard != null) {
            currentIndex = cards.indexOfFirst { 
                it.name == currentCard.name && it.image == currentCard.image 
            }.coerceAtLeast(0)
        }
    }
    
    // Состояние для анимации смены карточек
    var isAnimating by remember { mutableStateOf(false) }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Text(
                        text = category.displayName,
                        fontSize = 24.sp,
                        fontWeight = FontWeight.Bold,
                        color = Color.White
                    )
                },
                navigationIcon = {
                    IconButton(onClick = onBackClick) {
                        Icon(
                            imageVector = Icons.Default.ArrowBack,
                            contentDescription = "Назад",
                            tint = Color.White
                        )
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFFF6B6B),
                    titleContentColor = Color.White
                )
            )
        }
    ) { paddingValues ->
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(Color(0xFFF5F5F5))
                .padding(paddingValues)
                .pointerInput(Unit) {
                    // Обработка свайпов для переключения карточек
                    detectHorizontalDragGestures { change, dragAmount ->
                        if (!isAnimating) {
                            if (dragAmount > 50) {
                                // Свайп вправо - предыдущая карточка
                                isAnimating = true
                                viewModel.previousCard()
                                CoroutineScope(Dispatchers.Main).launch {
                                    delay(300)
                                    isAnimating = false
                                }
                            } else if (dragAmount < -50) {
                                // Свайп влево - следующая карточка
                                isAnimating = true
                                viewModel.nextCard()
                                CoroutineScope(Dispatchers.Main).launch {
                                    delay(300)
                                    isAnimating = false
                                }
                            }
                        }
                    }
                }
        ) {
            if (currentCard != null) {
                // Анимированное отображение карточки
                AnimatedVisibility(
                    visible = !isAnimating,
                    enter = fadeIn(animationSpec = tween(300)),
                    exit = fadeOut(animationSpec = tween(300))
                ) {
                    CardItem(
                        card = currentCard,
                        onSpeakText = { text, language -> viewModel.speakText(text, language) },
                        onPlaySound = { viewModel.playAnimalSound(currentCard) },
                        modifier = Modifier.fillMaxSize()
                    )
                }
                
                // Индикатор текущей карточки (снизу экрана)
                if (cards.size > 1) {
                    Row(
                        modifier = Modifier
                            .align(Alignment.BottomCenter)
                            .padding(bottom = 16.dp),
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        cards.forEachIndexed { index, _ ->
                            Box(
                                modifier = Modifier
                                    .size(if (index == currentIndex) 12.dp else 8.dp)
                                    .background(
                                        color = if (index == currentIndex) 
                                            Color(0xFFFF6B6B) else Color(0xFFCCCCCC),
                                        shape = CircleShape
                                    )
                            )
                        }
                    }
                }
            } else {
                // Если нет карточек, показываем сообщение
                Text(
                    text = "Карточки не найдены",
                    modifier = Modifier.align(Alignment.Center),
                    fontSize = 20.sp,
                    color = Color.Gray
                )
            }
        }
    }
}

