package com.educationalcards.app.ui.components

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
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

/**
 * Компонент для отображения одной карточки
 * @param card модель карточки для отображения
 * @param onSpeakText callback при нажатии на слово (text, language)
 */
@Composable
fun CardItem(
    card: CardModel,
    onSpeakText: (String, String) -> Unit,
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
                    .padding(24.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.Center
            ) {
                // Изображение карточки (больше и без анимации)
                CardImage(
                    imageName = card.image,
                    modifier = Modifier
                        .fillMaxWidth(0.9f)
                        .fillMaxHeight(0.65f)
                )
                
                Spacer(modifier = Modifier.height(24.dp))
                
                // Три языка в ряд
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceEvenly,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    // Русский
                    LanguageText(
                        text = card.name,
                        color = Color(0xFFFF6B6B),
                        onClick = { onSpeakText(card.name, "ru") }
                    )
                    
                    // Английский
                    LanguageText(
                        text = card.en ?: "—",
                        color = Color(0xFF4CAF50),
                        onClick = { card.en?.let { onSpeakText(it, "en") } }
                    )
                    
                    // Испанский
                    LanguageText(
                        text = card.es ?: "—",
                        color = Color(0xFFFF9800),
                        onClick = { card.es?.let { onSpeakText(it, "es") } }
                    )
                }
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

