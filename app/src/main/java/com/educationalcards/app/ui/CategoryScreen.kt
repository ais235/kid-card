package com.educationalcards.app.ui

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.itemsIndexed
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
import androidx.navigation.NavType
import androidx.navigation.navArgument
import android.os.Bundle
import coil.compose.AsyncImage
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
    
    // Загрузить карточки при запуске экрана
    LaunchedEffect(categoryKey, subcategoryKey) {
        viewModel.loadCards(categoryKey, subcategoryKey)
    }
    
    // Определить заголовок (подкатегория или категория)
    val title = when {
        subcategory != null -> subcategory!!.translations[interfaceLanguage]
            ?: subcategory!!.translations["ru"]
            ?: subcategory!!.key
        category != null -> category!!.translations[interfaceLanguage]
            ?: category!!.translations["ru"]
            ?: category!!.key
        else -> "Карточки"
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(title) },
                navigationIcon = {
                    IconButton(onClick = { navController.popBackStack() }) {
                        Icon(Icons.Default.ArrowBack, contentDescription = "Назад")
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
                            // Гарантируем что все значения - строки перед формированием route
                            val safeCategoryKey = categoryKey.toString()
                            val safeSubcatKey = (subcategoryKey ?: "null").toString()
                            val safeIndex = index.toString()
                            val route = "card_detail/$safeCategoryKey/$safeSubcatKey/$safeIndex"
                            
                            try {
                                navController.navigate(route)
                            } catch (e: Exception) {
                                // Fallback: попробуем с явным null
                                val fallbackRoute = "card_detail/$safeCategoryKey/null/$safeIndex"
                                navController.navigate(fallbackRoute)
                            }
                        }
                    )
                }
            }
        }
    }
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
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(12.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.Center
        ) {
            // Изображение карточки
            AsyncImage(
                model = "file:///android_asset/$cardImage",
                contentDescription = cardTitle,
                modifier = Modifier
                    .size(80.dp)
                    .padding(bottom = 8.dp)
            )
            
            // Название карточки на языке интерфейса
            Text(
                text = cardTitle,
                style = MaterialTheme.typography.bodyMedium,
                textAlign = TextAlign.Center,
                maxLines = 2,
                modifier = Modifier.fillMaxWidth()
            )
        }
    }
}
