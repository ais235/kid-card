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
import com.educationalcards.app.ui.*
import com.educationalcards.app.ui.theme.getBalooTypography
import com.educationalcards.app.viewmodel.CardViewModel

/**
 * Главная Activity приложения (версия 2.0)
 * Использует Navigation Compose для навигации между экранами
 */
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        setContent {
            MaterialTheme(
                typography = getBalooTypography()
            ) {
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
                        // Главный экран с категориями (сетка 3×2)
                        composable("main") {
                            MainScreen(
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран настроек
                        composable("settings") {
                            SettingsScreen(
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран выбора языка интерфейса
                        composable("settings/interface_language") {
                            InterfaceLanguageScreen(
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран выбора языков для карточек
                        composable("settings/card_languages") {
                            CardLanguagesScreen(
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран подкатегорий (сетка 3×2)
                        composable(
                            route = "subcategory/{categoryKey}",
                            arguments = listOf(
                                navArgument("categoryKey") { type = NavType.StringType }
                            )
                        ) { backStackEntry ->
                            val categoryKey = backStackEntry.arguments?.getString("categoryKey") ?: ""
                            SubcategoryScreen(
                                categoryKey = categoryKey,
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран списка карточек без подкатегории (сетка 3×2)
                        composable(
                            route = "cards/{categoryKey}",
                            arguments = listOf(
                                navArgument("categoryKey") { type = NavType.StringType }
                            )
                        ) { backStackEntry ->
                            val categoryKey = backStackEntry.arguments?.getString("categoryKey") ?: ""
                            CategoryScreen(
                                categoryKey = categoryKey,
                                subcategoryKey = null,
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран списка карточек с подкатегорией (сетка 3×2)
                        composable(
                            route = "cards/{categoryKey}/{subcategoryKey}",
                            arguments = listOf(
                                navArgument("categoryKey") { type = NavType.StringType },
                                navArgument("subcategoryKey") { type = NavType.StringType }
                            )
                        ) { backStackEntry ->
                            val categoryKey = backStackEntry.arguments?.getString("categoryKey") ?: ""
                            val subcategoryKey = backStackEntry.arguments?.getString("subcategoryKey")
                            CategoryScreen(
                                categoryKey = categoryKey,
                                subcategoryKey = subcategoryKey,
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран полноэкранного просмотра карточки (с подкатегорией)
                        composable(
                            route = "card_detail/{categoryKey}/{subcategoryKey}/{cardIndex}",
                            arguments = listOf(
                                navArgument("categoryKey") { type = NavType.StringType },
                                navArgument("subcategoryKey") { type = NavType.StringType },
                                navArgument("cardIndex") { type = NavType.IntType }
                            )
                        ) { backStackEntry ->
                            val categoryKey = backStackEntry.arguments?.getString("categoryKey") ?: ""
                            val subcategoryKey = backStackEntry.arguments?.getString("subcategoryKey")
                            val cardIndex = backStackEntry.arguments?.getInt("cardIndex") ?: 0
                            CardDetailScreen(
                                categoryKey = categoryKey,
                                subcategoryKey = subcategoryKey,
                                cardIndex = cardIndex,
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                        
                        // Экран полноэкранного просмотра карточки (без подкатегории)
                        composable(
                            route = "card_detail/{categoryKey}/{cardIndex}",
                            arguments = listOf(
                                navArgument("categoryKey") { type = NavType.StringType },
                                navArgument("cardIndex") { type = NavType.IntType }
                            )
                        ) { backStackEntry ->
                            val categoryKey = backStackEntry.arguments?.getString("categoryKey") ?: ""
                            val cardIndex = backStackEntry.arguments?.getInt("cardIndex") ?: 0
                            CardDetailScreen(
                                categoryKey = categoryKey,
                                subcategoryKey = null,
                                cardIndex = cardIndex,
                                viewModel = viewModel,
                                navController = navController
                            )
                        }
                    }
                }
            }
        }
    }
}
