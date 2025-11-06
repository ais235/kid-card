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
import com.educationalcards.app.data.InterfaceStrings
import com.educationalcards.app.data.Language
import com.educationalcards.app.viewmodel.CardViewModel

/**
 * Экран выбора языка интерфейса
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun InterfaceLanguageScreen(
    viewModel: CardViewModel,
    navController: NavController
) {
    val availableLanguages by viewModel.availableLanguages.collectAsState()
    val interfaceLanguage by viewModel.interfaceLanguage.collectAsState()
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(InterfaceStrings.getString("interface_language", interfaceLanguage)) },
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
            item {
                Text(
                    text = InterfaceStrings.getString("select_interface_language", interfaceLanguage),
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(bottom = 8.dp)
                )
            }
            
            items(availableLanguages) { language ->
                InterfaceLanguageRadioItem(
                    language = language,
                    isSelected = interfaceLanguage == language.code,
                    onSelect = {
                        viewModel.setInterfaceLanguage(language.code)
                        navController.popBackStack()
                    }
                )
            }
        }
    }
}

