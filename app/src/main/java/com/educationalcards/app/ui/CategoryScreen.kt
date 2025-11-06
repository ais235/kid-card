package com.educationalcards.app.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.itemsIndexed
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.material.icons.filled.Stop
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.navigation.NavController
import androidx.navigation.NavType
import androidx.navigation.navArgument
import android.os.Bundle
import coil.compose.AsyncImage
import com.educationalcards.app.data.InterfaceStrings
import com.educationalcards.app.viewmodel.CardViewModel

/**
 * Экран списка карточек (сетка 3×2)
 * Показывает карточки в виде сетки, при клике открывается полноэкранный просмотр
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CategoryScreen(
    categoryKey: String,
    subcategoryKey: String?,
    viewModel: CardViewModel,
    navController: NavController
) {
    val cards by viewModel.cards.collectAsState()
    val category by viewModel.currentCategory.collectAsState()
    val subcategory by viewModel.currentSubcategory.collectAsState()
    val interfaceLanguage by viewModel.interfaceLanguage.collectAsState()
    val isCarouselPlaying by viewModel.isCarouselPlaying.collectAsState()
    val selectedCardLanguages by viewModel.selectedCardLanguages.collectAsState()
    val selectedCarouselLanguages by viewModel.selectedCarouselLanguages.collectAsState()
    val currentCardIndex by viewModel.currentCardIndex.collectAsState()
    val availableLanguages by viewModel.availableLanguages.collectAsState()
    
    var showCarouselSettingsDialog by remember { mutableStateOf(false) }
    
    // Загрузить карточки при запуске экрана
    LaunchedEffect(categoryKey, subcategoryKey) {
        viewModel.loadCards(categoryKey, subcategoryKey)
    }
    
    // Автоматическое открытие карточки при карусели
    // Используем ключ для предотвращения повторных навигаций
    var lastNavigatedIndex by remember { mutableStateOf(-1) }
    
    LaunchedEffect(currentCardIndex, isCarouselPlaying) {
        if (isCarouselPlaying && cards.isNotEmpty() && currentCardIndex in cards.indices) {
            // Открываем карточку только если индекс изменился или это первый запуск
            if (lastNavigatedIndex != currentCardIndex) {
                lastNavigatedIndex = currentCardIndex
                // Открываем карточку в полноэкранном режиме
                if (subcategoryKey != null) {
                    navController.navigate("card_detail/$categoryKey/$subcategoryKey/$currentCardIndex")
                } else {
                    navController.navigate("card_detail/$categoryKey/$currentCardIndex")
                }
            }
        } else if (!isCarouselPlaying) {
            // Сбрасываем индекс при остановке карусели
            lastNavigatedIndex = -1
        }
    }
    
    // Определить заголовок (подкатегория или категория)
    val title = when {
        subcategory != null -> subcategory!!.translations[interfaceLanguage]
            ?: subcategory!!.translations["ru"]
            ?: subcategory!!.key
        category != null -> category!!.translations[interfaceLanguage]
            ?: category!!.translations["ru"]
            ?: category!!.key
        else -> InterfaceStrings.getString("app_name", interfaceLanguage)
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(title) },
                navigationIcon = {
                    IconButton(onClick = { 
                        viewModel.stopCarousel()
                        navController.popBackStack() 
                    }) {
                        Icon(Icons.Default.ArrowBack, contentDescription = InterfaceStrings.getString("back", interfaceLanguage))
                    }
                },
                actions = {
                    // Кнопка настроек карусели
                    IconButton(onClick = { showCarouselSettingsDialog = true }) {
                        Icon(Icons.Default.Settings, contentDescription = InterfaceStrings.getString("settings", interfaceLanguage))
                    }
                    // Кнопка плей/стоп
                    IconButton(
                        onClick = {
                            if (isCarouselPlaying) {
                                viewModel.stopCarousel()
                            } else {
                                viewModel.startCarousel()
                            }
                        },
                        enabled = cards.isNotEmpty()
                    ) {
                        Icon(
                            if (isCarouselPlaying) Icons.Default.Stop else Icons.Default.PlayArrow,
                            contentDescription = if (isCarouselPlaying) 
                                InterfaceStrings.getString("stop", interfaceLanguage) 
                            else 
                                InterfaceStrings.getString("start_carousel", interfaceLanguage)
                        )
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        }
    ) { paddingValues ->
        if (cards.isEmpty()) {
            // Показываем индикатор загрузки
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(paddingValues),
                contentAlignment = Alignment.Center
            ) {
                CircularProgressIndicator()
            }
        } else {
            // Сетка карточек (3 строки × 2 колонки)
            LazyVerticalGrid(
                columns = GridCells.Fixed(2), // 2 колонки
                contentPadding = PaddingValues(16.dp),
                horizontalArrangement = Arrangement.spacedBy(16.dp),
                verticalArrangement = Arrangement.spacedBy(16.dp),
                modifier = Modifier
                    .fillMaxSize()
                    .padding(paddingValues)
            ) {
                itemsIndexed(cards) { index, card ->
                    CardPreviewItem(
                        cardId = card.id,
                        cardImage = card.image,
                        cardTitle = card.translations[interfaceLanguage]
                            ?: card.translations["ru"]
                            ?: card.id,
                        onClick = {
                            // Переход на полноэкранный просмотр карточки
                            // Используем разные route для категорий с подкатегориями и без
                            if (subcategoryKey != null) {
                                // С подкатегорией
                                navController.navigate("card_detail/$categoryKey/$subcategoryKey/$index")
                            } else {
                                // Без подкатегории - используем route без subcategoryKey
                                navController.navigate("card_detail/$categoryKey/$index")
                            }
                        }
                    )
                }
            }
        }
        
        // Диалог настроек карусели
        if (showCarouselSettingsDialog) {
            CarouselSettingsDialog(
                availableLanguages = selectedCardLanguages,
                selectedLanguages = selectedCarouselLanguages,
                allLanguages = availableLanguages,
                interfaceLanguage = interfaceLanguage,
                onDismiss = { showCarouselSettingsDialog = false },
                onToggleLanguage = { languageCode ->
                    viewModel.toggleCarouselLanguage(languageCode)
                }
            )
        }
    }
}

/**
 * Диалог настроек карусели для выбора языков озвучки
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CarouselSettingsDialog(
    availableLanguages: List<String>,
    selectedLanguages: List<String>,
    allLanguages: List<com.educationalcards.app.data.Language>,
    interfaceLanguage: String,
    onDismiss: () -> Unit,
    onToggleLanguage: (String) -> Unit
) {
    AlertDialog(
        onDismissRequest = onDismiss,
        title = {
            Text(InterfaceStrings.getString("carousel_settings", interfaceLanguage))
        },
        text = {
            Column(
                modifier = Modifier.fillMaxWidth(),
                verticalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                Text(
                    text = InterfaceStrings.getString("select_carousel_languages", interfaceLanguage),
                    style = MaterialTheme.typography.bodyMedium
                )
                
                // Показываем только те языки, которые есть в selectedCardLanguages
                availableLanguages.forEach { languageCode ->
                    val language = allLanguages.find { it.code == languageCode }
                    val languageName = language?.native ?: language?.name ?: languageCode
                    val isSelected = selectedLanguages.contains(languageCode)
                    
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(vertical = 4.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Checkbox(
                            checked = isSelected,
                            onCheckedChange = { onToggleLanguage(languageCode) }
                        )
                        Spacer(modifier = Modifier.width(8.dp))
                        Text(
                            text = languageName,
                            style = MaterialTheme.typography.bodyLarge
                        )
                    }
                }
            }
        },
        confirmButton = {
            TextButton(onClick = onDismiss) {
                Text(InterfaceStrings.getString("done", interfaceLanguage))
            }
        }
    )
}

/**
 * Превью карточки для списка
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CardPreviewItem(
    cardId: String,
    cardImage: String,
    cardTitle: String,
    onClick: () -> Unit
) {
    Card(
        onClick = onClick,
        modifier = Modifier
            .fillMaxWidth()
            .aspectRatio(1f), // Квадратная карточка
        elevation = CardDefaults.cardElevation(defaultElevation = 4.dp)
    ) {
        Box(
            modifier = Modifier.fillMaxSize()
        ) {
            // Изображение карточки на весь размер
            AsyncImage(
                model = "file:///android_asset/$cardImage",
                contentDescription = cardTitle,
                modifier = Modifier.fillMaxSize(),
                contentScale = ContentScale.Crop // Обрезка для заполнения всего пространства
            )
            
            // Градиентный оверлей снизу для читаемости текста
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(80.dp)
                    .align(Alignment.BottomCenter)
                    .background(
                        brush = androidx.compose.ui.graphics.Brush.verticalGradient(
                            colors = listOf(
                                Color.Transparent,
                                Color.Black.copy(alpha = 0.7f)
                            )
                        )
                    )
            )
            
            // Название карточки поверх изображения внизу
            Text(
                text = cardTitle,
                style = MaterialTheme.typography.titleLarge.copy(
                    fontWeight = FontWeight.Bold,
                    fontSize = 18.sp,
                    color = Color.White
                ),
                textAlign = TextAlign.Center,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier
                    .align(Alignment.BottomCenter)
                    .padding(horizontal = 12.dp, vertical = 16.dp)
                    .shadow(
                        elevation = 4.dp,
                        shape = MaterialTheme.shapes.small
                    )
            )
        }
    }
}
