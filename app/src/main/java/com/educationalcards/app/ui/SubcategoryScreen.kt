package com.educationalcards.app.ui

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.background
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material3.*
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
import com.educationalcards.app.data.InterfaceStrings
import com.educationalcards.app.data.SubcategoryData
import com.educationalcards.app.viewmodel.CardViewModel
import coil.compose.AsyncImage

/**
 * Экран подкатегорий
 * Отображает подкатегории в сетке 3 строки × 2 колонки
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SubcategoryScreen(
    categoryKey: String,
    viewModel: CardViewModel,
    navController: NavController
) {
    val category by viewModel.currentCategory.collectAsState()
    val interfaceLanguage by viewModel.interfaceLanguage.collectAsState()
    
    // Загрузить категорию при запуске экрана
    LaunchedEffect(categoryKey) {
        viewModel.loadCategory(categoryKey)
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Text(
                        category?.translations?.get(interfaceLanguage)
                            ?: category?.translations?.get("ru")
                            ?: category?.key 
                            ?: InterfaceStrings.getString("category", interfaceLanguage)
                    )
                },
                navigationIcon = {
                    IconButton(onClick = { navController.popBackStack() }) {
                        Icon(Icons.Default.ArrowBack, contentDescription = InterfaceStrings.getString("back", interfaceLanguage))
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        }
    ) { paddingValues ->
        // Сетка подкатегорий 3×2
        LazyVerticalGrid(
            columns = GridCells.Fixed(2), // 2 колонки
            modifier = Modifier
                .fillMaxSize()
                .padding(paddingValues)
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
            horizontalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            category?.subcategories?.let { subcategories ->
                items(subcategories) { subcategory ->
                    SubcategoryCard(
                        subcategory = subcategory,
                        interfaceLanguage = interfaceLanguage,
                        onClick = {
                            navController.navigate("cards/$categoryKey/${subcategory.key}")
                        }
                    )
                }
            }
        }
    }
}

/**
 * Карточка подкатегории
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SubcategoryCard(
    subcategory: SubcategoryData,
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
            // Иконка подкатегории
            AsyncImage(
                model = "file:///android_asset/${subcategory.icon}",
                contentDescription = subcategory.translations[interfaceLanguage]
                    ?: subcategory.translations["ru"]
                    ?: subcategory.key,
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
            
            // Название подкатегории на языке интерфейса
            Text(
                text = subcategory.translations[interfaceLanguage]
                    ?: subcategory.translations["ru"]
                    ?: subcategory.key,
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

