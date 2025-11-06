package com.educationalcards.app.ui

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.background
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
import androidx.compose.foundation.layout.Box
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.navigation.NavController
import coil.compose.AsyncImage
import com.educationalcards.app.data.CategoryData
import com.educationalcards.app.data.InterfaceStrings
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
                title = { Text(InterfaceStrings.getString("app_name", interfaceLanguage)) },
                actions = {
                    // Кнопка настроек (шестеренка)
                    IconButton(onClick = { navController.navigate("settings") }) {
                        Icon(Icons.Default.Settings, contentDescription = InterfaceStrings.getString("settings", interfaceLanguage))
                    }
                    // Кнопка выхода из приложения
                    val activity = LocalContext.current as? Activity
                    IconButton(onClick = { 
                        activity?.finishAffinity()
                    }) {
                        Icon(Icons.Default.ExitToApp, contentDescription = InterfaceStrings.getString("back", interfaceLanguage))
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
        Box(
            modifier = Modifier.fillMaxSize()
        ) {
            // Иконка категории
            AsyncImage(
                model = "file:///android_asset/${category.icon}",
                contentDescription = category.translations[interfaceLanguage]
                    ?: category.translations["ru"]
                    ?: category.key,
                modifier = Modifier.fillMaxSize()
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
            
            // Название категории на языке интерфейса
            Text(
                text = category.translations[interfaceLanguage]
                    ?: category.translations["ru"]
                    ?: category.key,
                style = MaterialTheme.typography.titleLarge.copy(
                    fontWeight = FontWeight.Bold
                ),
                color = Color.White,
                textAlign = TextAlign.Center,
                maxLines = 2,
                modifier = Modifier
                    .fillMaxWidth()
                    .align(Alignment.BottomCenter)
                    .padding(horizontal = 12.dp, vertical = 16.dp)
            )
        }
    }
}
