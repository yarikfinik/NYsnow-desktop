# NySnow Desktop

**RU:** Зимний оверлей для рабочего стола Windows 10/11 (x64): объёмные сугробы на окнах, снежный взрыв при сворачивании, буря с сопротивлением саням Деда Мороза, мини-снегоход, гирлянда с тёплым боке, сбор подарков, ёлка, перетаскиваемый снеговик и управление из трея.

**EN:** Winter desktop overlay for Windows 10/11 (x64): snowdrifts on active windows, snow burst on minimize, storm with Santa sleigh resistance, mini snowplow, warm bokeh garland, gift pickup, Christmas tree, draggable tiered snowman, and system tray controls.

## Установка / Install
- **RU:**
  1. Скачайте `NySnow_Setup.exe` из раздела **Releases**.
  2. Запустите его и нажмите «СКАЧАТЬ И УСТАНОВИТЬ» — помощник сам скачает и запустит `NySnowDesktop.exe`.
  3. Вернуть скрытый виджет: `Ctrl + Shift + S`. Выход из режима лопатки: `Esc`.
- **EN:**
  1. Download `NySnow_Setup.exe` from **Releases**.
  2. Run it and click **DOWNLOAD & INSTALL** — the setup assistant fetches and launches `NySnowDesktop.exe`.
  3. Restore hidden widget: `Ctrl + Shift + S`. Exit shovel mode: `Esc`.

## Сборка из исходников / Build from source
```powershell
pip install PyQt6 pyinstaller
pyinstaller --noconfirm --clean --onefile --windowed --name "NySnowDesktop" nysnow_desktop_release.py
pyinstaller --noconfirm --clean --onefile --windowed --name "NySnow_Setup" setup_assistant.py
```

## Примечания / Notes
- **RU:** Конфиг `nysnow_config.json` создаётся автоматически рядом с `.exe`. Если Windows SmartScreen предупредит о неподписанном файле, нажмите «Подробнее» → «Выполнить в любом случае».
- **EN:** `nysnow_config.json` is created next to the executable. If Windows SmartScreen warns about an unsigned binary, click **More info** → **Run anyway**.

---
Developer: Finikovskiy (Yaroslav Finikovskiy)
