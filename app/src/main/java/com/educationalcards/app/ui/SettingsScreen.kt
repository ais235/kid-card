package com.educationalcards.app.ui

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
import com.educationalcards.app.data.Language
import com.educationalcards.app.viewmodel.CardViewModel

/**
 * Экран настроек приложения
 * Позволяет выбрать 3 языка для карточек из доступного списка
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SettingsScreen(
    viewModel: CardViewModel,
    navController: NavController
) {
    val availableLanguages by viewModel.availableLanguages.collectAsState()
    val selectedLanguages by viewModel.selectedCardLanguages.collectAsState()
    val interfaceLanguage by viewModel.interfaceLanguage.collectAsState()
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Настройки") },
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
        LazyColumn(
            modifier = Modifier
                .fillMaxSize()
                .padding(paddingValues)
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            // Заголовок
            item {
                Text(
                    text = "Выберите 3 языка для карточек",
                    style = MaterialTheme.typography.titleLarge,
                    modifier = Modifier.padding(bottom = 16.dp)
                )
            }
            
            // Список языков с чекбоксами
            items(availableLanguages) { language ->
                LanguageCheckboxItem(
                    language = language,
                    isSelected = selectedLanguages.contains(language.code),
                    isEnabled = selectedLanguages.size < 3 || selectedLanguages.contains(language.code),
                    onToggle = { viewModel.toggleLanguage(language.code) }
                )
            }
            
            // Кнопка сохранения
            item {
                Spacer(modifier = Modifier.height(24.dp))
                
                Button(
                    onClick = {
                        viewModel.saveSettings()
                        navController.popBackStack()
                    },
                    modifier = Modifier.fillMaxWidth(),
                    enabled = selectedLanguages.size == 3
                ) {
                    Text("Сохранить")
                }
                
                if (selectedLanguages.size != 3) {
                    Text(
                        text = "Выбрано: ${selectedLanguages.size}/3",
                        style = MaterialTheme.typography.bodySmall,
                        color = MaterialTheme.colorScheme.error,
                        modifier = Modifier.padding(top = 8.dp)
                    )
                }
            }
        }
    }
}

/**
 * Элемент списка языка с чекбоксом
 */
@Composable
fun LanguageCheckboxItem(
    language: Language,
    isSelected: Boolean,
    isEnabled: Boolean,
    onToggle: () -> Unit
) {
    Surface(
        modifier = Modifier.fillMaxWidth(),
        onClick = { if (isEnabled) onToggle() },
        tonalElevation = if (isSelected) 4.dp else 0.dp
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Checkbox(
                checked = isSelected,
                onCheckedChange = { if (isEnabled) onToggle() },
                enabled = isEnabled
            )
            
            Spacer(modifier = Modifier.width(16.dp))
            
            Column {
                Text(
                    text = language.name,
                    style = MaterialTheme.typography.bodyLarge
                )
                Text(
                    text = language.native,
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
        }
    }
}

