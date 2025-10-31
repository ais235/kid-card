package com.educationalcards.app

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.ui.Modifier
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import com.educationalcards.app.data.CategoryData
import com.educationalcards.app.ui.CategoryScreen
import com.educationalcards.app.ui.MainScreen
import com.educationalcards.app.viewmodel.CardViewModel

/**
 * Главная Activity приложения
 * Использует Navigation Compose для навигации между экранами
 */
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        setContent {
            MaterialTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    // Навигация между экранами
                    val navController = rememberNavController()
                    val viewModel: CardViewModel = viewModel()
                    
                    NavHost(
                        navController = navController,
                        startDestination = "main"
                    ) {
                        // Главный экран с категориями
                        composable("main") {
                            MainScreen(
                                viewModel = viewModel,
                                onCategoryClick = { category ->
                                    // Переход на экран категории через ключ категории
                                    navController.navigate("category/${category.category}")
                                }
                            )
                        }
                        
                        // Экран категории с карточками
                        composable(
                            route = "category/{categoryKey}",
                            arguments = listOf(navArgument("categoryKey") { type = NavType.StringType })
                        ) { backStackEntry ->
                            // Получаем ключ категории из аргументов
                            val categoryKey = backStackEntry.arguments?.getString("categoryKey") ?: ""
                            
                            // Находим категорию по ключу
                            val category = viewModel.categories.value.find { it.category == categoryKey }
                            
                            if (category != null) {
                                CategoryScreen(
                                    category = category,
                                    onBackClick = { navController.popBackStack() },
                                    viewModel = viewModel
                                )
                            } else {
                                // Если категория не найдена, возвращаемся назад
                                navController.popBackStack()
                            }
                        }
                    }
                }
            }
        }
    }
}

