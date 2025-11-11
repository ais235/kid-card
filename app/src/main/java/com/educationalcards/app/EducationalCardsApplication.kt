package com.educationalcards.app

import android.app.Application
import com.my.tracker.MyTracker
import com.my.target.common.MyTargetConfig

/**
 * Application класс для инициализации SDK
 * Инициализирует MyTracker и myTarget SDK при запуске приложения
 */
class EducationalCardsApplication : Application() {
    
    override fun onCreate() {
        super.onCreate()
        
        // Инициализация MyTracker SDK
        // SDK ключ: 49137283774018971869
        MyTracker.initTracker("49137283774018971869", this)
        
        // Инициализация myTarget SDK
        // Включаем режим отладки для разработки (отключить в production)
        MyTargetConfig.setDebugMode(BuildConfig.DEBUG)
    }
}

