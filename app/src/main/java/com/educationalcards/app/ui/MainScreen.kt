package com.educationalcards.app.ui

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material.icons.filled.ExitToApp
import androidx.compose.material3.*
import androidx.compose.ui.platform.LocalContext
import android.app.Activity
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
import coil.compose.AsyncImage
import com.educationalcards.app.data.CategoryData
import com.educationalcards.app.viewmodel.CardViewModel

/**
 * Главный экран приложения
 * Отображает сетку категорий карточек (3 строки × 2 колонки)
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MainScreen(
    viewModel: CardViewModel,
    navController: NavController
) {
    val categories by viewModel.categories.collectAsState()
    val interfaceLanguage by viewModel.interfaceLanguage.collectAsState()
    
    // Загрузить категории при запуске экрана
    LaunchedEffect(Unit) {
        viewModel.loadAllCategories()
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Развивающие карточки") },
                actions = {
                    // Кнопка настроек (шестеренка)
                    IconButton(onClick = { navController.navigate("settings") }) {
                        Icon(Icons.Default.Settings, contentDescription = "Настройки")
                    }
                    // Кнопка выхода из приложения
                    val activity = LocalContext.current as? Activity
                    IconButton(onClick = { 
                        activity?.finishAffinity()
                    }) {
                        Icon(Icons.Default.ExitToApp, contentDescription = "Выход")
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        }
    ) { paddingValues ->
        if (categories.isEmpty()) {
            // Показываем индикатор загрузки пока категории загружаются
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(paddingValues),
                contentAlignment = Alignment.Center
            ) {
                CircularProgressIndicator()
            }
        } else {
            // Сетка категорий (3 строки × 2 колонки)
            LazyVerticalGrid(
                columns = GridCells.Fixed(2), // 2 колонки
                contentPadding = PaddingValues(16.dp),
                horizontalArrangement = Arrangement.spacedBy(16.dp),
                verticalArrangement = Arrangement.spacedBy(16.dp),
                modifier = Modifier
                    .fillMaxSize()
                    .padding(paddingValues)
            ) {
                items(categories) { category ->
                    CategoryCard(
                        category = category,
                        interfaceLanguage = interfaceLanguage,
                        onClick = {
                            // Если есть подкатегории - переход на экран подкатегорий
                            // Если нет - переход напрямую на экран карточек
                            if (category.hasSubcategories) {
                                navController.navigate("subcategory/${category.key}")
                            } else {
                                navController.navigate("cards/${category.key}")
                            }
                        }
                    )
                }
            }
        }
    }
}

/**
 * Карточка категории для главного экрана
 * @param category данные категории
 * @param interfaceLanguage код языка интерфейса
 * @param onClick callback при нажатии
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CategoryCard(
    category: CategoryData,
    interfaceLanguage: String,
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
            // Иконка категории
            AsyncImage(
                model = "file:///android_asset/${category.icon}",
                contentDescription = category.translations[interfaceLanguage],
                modifier = Modifier
                    .size(80.dp)
                    .padding(bottom = 8.dp)
            )
            
            // Название категории на языке интерфейса
            Text(
                text = category.translations[interfaceLanguage]
                    ?: category.translations["ru"]
                    ?: category.key,
                style = MaterialTheme.typography.bodyMedium,
                textAlign = TextAlign.Center,
                maxLines = 2,
                modifier = Modifier.fillMaxWidth()
            )
        }
    }
}
