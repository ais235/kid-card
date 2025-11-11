# 📦 Инструкция по сборке релизного APK

## ✅ Подготовка к релизу

### 1. Проверка конфигурации

Проект уже настроен для релизной сборки:
- ✅ Версия: `1.0.0` (versionCode: 1, versionName: "1.0.0")
- ✅ Минификация включена (`minifyEnabled true`)
- ✅ Сжатие ресурсов включено (`shrinkResources true`)
- ✅ ProGuard правила настроены для всех SDK
- ✅ Debug режим отключен в release сборке

### 2. Создание Keystore (если еще не создан)

Для подписи релизного APK необходим keystore файл. Если у вас его еще нет:

```bash
keytool -genkey -v -keystore educational-cards-release.jks -keyalg RSA -keysize 2048 -validity 10000 -alias educational-cards-key
```

**Важно:** Сохраните пароль и информацию о keystore в безопасном месте!

### 3. Настройка signing configs в build.gradle

Добавьте в файл `app/build.gradle` секцию `signingConfigs`:

```groovy
android {
    // ... существующий код ...
    
    signingConfigs {
        release {
            storeFile file('path/to/your/educational-cards-release.jks')
            storePassword 'your-store-password'
            keyAlias 'educational-cards-key'
            keyPassword 'your-key-password'
        }
    }
    
    buildTypes {
        release {
            // ... существующий код ...
            signingConfig signingConfigs.release
        }
    }
}
```

**⚠️ ВАЖНО:** Не коммитьте пароли в Git! Используйте переменные окружения или файл `keystore.properties`:

#### Вариант 1: Использование keystore.properties (рекомендуется)

1. Создайте файл `keystore.properties` в корне проекта (не коммитьте его в Git!):
```properties
storePassword=your-store-password
keyPassword=your-key-password
keyAlias=educational-cards-key
storeFile=path/to/your/educational-cards-release.jks
```

2. Добавьте в `app/build.gradle`:
```groovy
// В начале файла, после plugins
def keystorePropertiesFile = rootProject.file("keystore.properties")
def keystoreProperties = new Properties()
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(new FileInputStream(keystorePropertiesFile))
}

android {
    signingConfigs {
        release {
            storeFile file(keystoreProperties['storeFile'])
            storePassword keystoreProperties['storePassword']
            keyAlias keystoreProperties['keyAlias']
            keyPassword keystoreProperties['keyPassword']
        }
    }
    
    buildTypes {
        release {
            signingConfig signingConfigs.release
        }
    }
}
```

3. Добавьте в `.gitignore`:
```
keystore.properties
*.jks
*.keystore
```

#### Вариант 2: Использование переменных окружения

```groovy
signingConfigs {
    release {
        storeFile file(System.getenv("KEYSTORE_FILE") ?: "default.jks")
        storePassword System.getenv("KEYSTORE_PASSWORD") ?: ""
        keyAlias System.getenv("KEY_ALIAS") ?: ""
        keyPassword System.getenv("KEY_PASSWORD") ?: ""
    }
}
```

## 🔨 Сборка релизного APK

### Способ 1: Через Android Studio

1. Откройте проект в Android Studio
2. Выберите **Build → Generate Signed Bundle / APK**
3. Выберите **APK**
4. Выберите ваш keystore файл и введите пароли
5. Выберите build variant: **release**
6. Нажмите **Finish**
7. APK будет создан в `app/release/app-release.apk`

### Способ 2: Через командную строку (Gradle)

```bash
# Windows
gradlew.bat assembleRelease

# Linux/Mac
./gradlew assembleRelease
```

APK будет создан в: `app/build/outputs/apk/release/app-release.apk`

### Способ 3: Сборка AAB (Android App Bundle) для Google Play

```bash
# Windows
gradlew.bat bundleRelease

# Linux/Mac
./gradlew bundleRelease
```

AAB будет создан в: `app/build/outputs/bundle/release/app-release.aab`

**Рекомендуется:** Используйте AAB для публикации в Google Play Store, так как это уменьшает размер загрузки для пользователей.

## 📋 Чек-лист перед релизом

- [ ] Версия приложения обновлена
- [ ] Keystore создан и настроен
- [ ] ProGuard правила проверены
- [ ] Приложение протестировано в release режиме
- [ ] Все SDK работают корректно (MyTracker, myTarget)
- [ ] Debug режим отключен (проверьте в коде)
- [ ] Иконка приложения настроена
- [ ] Название приложения корректное
- [ ] Разрешения проверены и обоснованы
- [ ] APK/AAB подписан корректно

## 🧪 Тестирование релизной сборки

Перед публикацией обязательно протестируйте релизную сборку:

1. Установите release APK на тестовое устройство:
```bash
adb install app/build/outputs/apk/release/app-release.apk
```

2. Проверьте:
   - ✅ Приложение запускается без ошибок
   - ✅ Все функции работают корректно
   - ✅ SDK инициализируются правильно
   - ✅ Нет крашей или ошибок
   - ✅ Производительность приемлемая

## 📤 Публикация в Google Play Store

1. Создайте аккаунт разработчика в Google Play Console
2. Создайте новое приложение
3. Загрузите AAB файл в раздел "Production" или "Internal testing"
4. Заполните описание, скриншоты, категорию
5. Укажите возрастной рейтинг (для детского приложения)
6. Настройте ценообразование (бесплатно/платно)
7. Отправьте на проверку

## 🔐 Безопасность

- ⚠️ **НИКОГДА** не коммитьте keystore файлы или пароли в Git
- ⚠️ Храните keystore в безопасном месте (резервные копии!)
- ⚠️ Используйте сильные пароли для keystore
- ⚠️ Ограничьте доступ к keystore файлам

## 📝 Текущая конфигурация

- **Application ID:** `com.educationalcards.app`
- **Version Code:** `1`
- **Version Name:** `1.0.0`
- **Min SDK:** `24` (Android 7.0)
- **Target SDK:** `34` (Android 14)
- **Compile SDK:** `34`

## 🆘 Решение проблем

### Ошибка: "Keystore file not found"
- Проверьте путь к keystore файлу
- Убедитесь, что файл существует

### Ошибка: "Wrong password"
- Проверьте правильность паролей
- Убедитесь, что используете правильный alias

### Ошибка ProGuard
- Проверьте `proguard-rules.pro`
- Убедитесь, что все необходимые классы сохранены

### APK слишком большой
- Проверьте, что `shrinkResources true` включено
- Убедитесь, что неиспользуемые ресурсы удалены
- Рассмотрите использование AAB вместо APK

---

**Готово к релизу!** 🚀

