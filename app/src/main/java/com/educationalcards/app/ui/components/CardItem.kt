package com.educationalcards.app.ui.components

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.VolumeUp
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import coil.compose.rememberAsyncImagePainter
import coil.request.ImageRequest
import com.educationalcards.app.data.CardModel
import com.educationalcards.app.data.InterfaceStrings

/**
 * Компонент для отображения одной карточки
 * @param card модель карточки для отображения
 * @param selectedLanguages список из 3 выбранных языков для отображения
 * @param onSpeakText callback при нажатии на слово (text, language)
 * @param onPlaySound callback при нажатии на кнопку воспроизведения звука животного
 */
@Composable
fun CardItem(
    card: CardModel,
    selectedLanguages: List<String>,
    interfaceLanguage: String = "ru",
    onSpeakText: (String, String) -> Unit,
    onPlaySound: () -> Unit,
    modifier: Modifier = Modifier
) {
    
    Box(
        modifier = modifier
            .fillMaxSize()
            .background(Color(0xFFF5F5F5))
            .padding(16.dp),
        contentAlignment = Alignment.Center
    ) {
        Card(
            modifier = Modifier
                .fillMaxWidth()
                .fillMaxHeight(0.85f),
            shape = RoundedCornerShape(32.dp),
            elevation = CardDefaults.cardElevation(defaultElevation = 8.dp),
            colors = CardDefaults.cardColors(
                containerColor = Color.White
            )
        ) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(16.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.SpaceBetween
            ) {
                // Верхняя часть: кнопка звука (если есть)
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(60.dp),
                    contentAlignment = Alignment.Center
                ) {
                    if (card.sound != null) {
                        Button(
                            onClick = onPlaySound,
                            modifier = Modifier
                                .size(56.dp),
                            shape = RoundedCornerShape(16.dp),
                            colors = ButtonDefaults.buttonColors(
                                containerColor = Color(0xFF9C27B0)
                            ),
                            contentPadding = PaddingValues(0.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Default.VolumeUp,
                                contentDescription = InterfaceStrings.getString("sound", interfaceLanguage),
                                modifier = Modifier.size(32.dp),
                                tint = Color.White
                            )
                        }
                    }
                }
                
                // Изображение карточки (выше и больше)
                CardImage(
                    imageName = card.image,
                    modifier = Modifier
                        .fillMaxWidth(0.95f)
                        .weight(1f)
                )
                
                Spacer(modifier = Modifier.height(16.dp))
                
                // Три выбранных языка в столбик
                Column(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    val colors = listOf(
                        Color(0xFFFF6B6B), // Красный
                        Color(0xFF4CAF50), // Зелёный
                        Color(0xFFFF9800)  // Оранжевый
                    )
                    
                    selectedLanguages.take(3).forEachIndexed { index, langCode ->
                        val translation = card.translations[langCode] 
                            ?: card.translations["ru"] 
                            ?: card.translations.values.firstOrNull() 
                            ?: "—"
                        LanguageText(
                            text = translation,
                            color = colors.getOrElse(index) { Color.Black },
                            onClick = { onSpeakText(translation, langCode) }
                        )
                    }
                }
                
                Spacer(modifier = Modifier.height(8.dp))
            }
        }
    }
}

/**
 * Компонент для отображения текста на языке с возможностью клика
 */
@Composable
fun LanguageText(
    text: String,
    color: Color,
    onClick: () -> Unit
) {
    Text(
        text = text,
        fontSize = 32.sp,
        fontWeight = FontWeight.Bold,
        color = color,
        textAlign = TextAlign.Center,
        modifier = Modifier
            .clickable { onClick() }
            .padding(8.dp)
    )
}

/**
 * Компонент для отображения изображения карточки
 * @param imageName имя файла изображения
 */
@Composable
fun CardImage(
    imageName: String,
    modifier: Modifier = Modifier
) {
    val context = LocalContext.current
    
    // Загрузка изображения из assets
    val painter = rememberAsyncImagePainter(
        model = ImageRequest.Builder(context)
            .data("file:///android_asset/images/$imageName")
            .build()
    )
    
    Box(
        modifier = modifier
            .clip(RoundedCornerShape(16.dp))
            .background(Color(0xFFF0F0F0)),
        contentAlignment = Alignment.Center
    ) {
        Image(
            painter = painter,
            contentDescription = imageName,
            modifier = Modifier.fillMaxSize(),
            contentScale = ContentScale.Fit
        )
    }
}

