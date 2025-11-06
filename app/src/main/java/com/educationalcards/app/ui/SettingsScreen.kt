package com.educationalcards.app.ui

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material3.*
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
import androidx.compose.material.icons.filled.ArrowForward
import com.educationalcards.app.data.InterfaceStrings
import com.educationalcards.app.data.Language
import com.educationalcards.app.viewmodel.CardViewModel

/**
 * Экран настроек приложения
 * Показывает два пункта меню для перехода к настройкам языка интерфейса и языков карточек
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SettingsScreen(
    viewModel: CardViewModel,
    navController: NavController
) {
    val interfaceLanguage by viewModel.interfaceLanguage.collectAsState()
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(InterfaceStrings.getString("settings", interfaceLanguage)) },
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
        LazyColumn(
            modifier = Modifier
                .fillMaxSize()
                .padding(paddingValues)
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            // Пункт меню: Язык интерфейса
            item {
                SettingsMenuItem(
                    title = InterfaceStrings.getString("interface_language", interfaceLanguage),
                    description = InterfaceStrings.getString("select_interface_language", interfaceLanguage),
                    interfaceLanguage = interfaceLanguage,
                    onClick = { navController.navigate("settings/interface_language") }
                )
            }
            
            // Пункт меню: Языки для карточек
            item {
                SettingsMenuItem(
                    title = InterfaceStrings.getString("card_languages", interfaceLanguage),
                    description = InterfaceStrings.getString("select_card_languages", interfaceLanguage),
                    interfaceLanguage = interfaceLanguage,
                    onClick = { navController.navigate("settings/card_languages") }
                )
            }
        }
    }
}

/**
 * Элемент меню настроек
 */
@Composable
fun SettingsMenuItem(
    title: String,
    description: String,
    interfaceLanguage: String,
    onClick: () -> Unit
) {
    Surface(
        modifier = Modifier.fillMaxWidth(),
        onClick = onClick
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Column(
                modifier = Modifier.weight(1f)
            ) {
                Text(
                    text = title,
                    style = MaterialTheme.typography.titleLarge
                )
                Text(
                    text = description,
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            Icon(
                Icons.Default.ArrowForward,
                contentDescription = InterfaceStrings.getString("go_to", interfaceLanguage),
                modifier = Modifier.padding(start = 8.dp)
            )
        }
    }
}

/**
 * Элемент списка языка с радиокнопкой для выбора языка интерфейса
 */
@Composable
fun InterfaceLanguageRadioItem(
    language: Language,
    isSelected: Boolean,
    onSelect: () -> Unit
) {
    Surface(
        modifier = Modifier.fillMaxWidth(),
        onClick = onSelect,
        tonalElevation = if (isSelected) 4.dp else 0.dp
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            RadioButton(
                selected = isSelected,
                onClick = onSelect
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

/**
 * Элемент списка языка с чекбоксом для выбора языков карточек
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

