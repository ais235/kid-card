# Инструкция по добавлению шрифта Baloo 2

## Шаг 1: Скачайте шрифт
1. Перейдите на https://fonts.google.com/specimen/Baloo+2
2. Нажмите "Download family"
3. Распакуйте архив

## Шаг 2: Добавьте файл в проект
1. Найдите файл `Baloo2-Regular.ttf` в распакованной папке
2. Скопируйте файл в папку `app/src/main/res/font/`
3. Переименуйте файл в `baloo2_regular.ttf` (все буквы строчные)

## Шаг 3: Обновите XML файл
Откройте файл `app/src/main/res/font/baloo2_regular.xml` и раскомментируйте строку:
```xml
<font android:fontStyle="normal" android:fontWeight="400" android:font="@font/baloo2_regular" />
```

Или замените содержимое на:
```xml
<?xml version="1.0" encoding="utf-8"?>
<font-family xmlns:android="http://schemas.android.com/apk/res/android">
    <font android:fontStyle="normal" android:fontWeight="400" android:font="@font/baloo2_regular" />
</font-family>
```

## Шаг 4: Пересоберите проект
После добавления файла пересоберите проект в Android Studio.

## Примечание
Если файл шрифта не добавлен, приложение будет использовать системный шрифт по умолчанию.


