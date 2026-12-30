# NySnow Desktop

**RU:** Зимний оверлей для рабочего стола Windows 10/11 (x64): объёмные сугробы на окнах, снежный взрыв при сворачивании, буря с сопротивлением саням Деда Мороза, мини-снегоход, гирлянда с тёплым боке, сбор подарков, ёлка, перетаскиваемый снеговик, проверка обновлений до запуска и управление из трея.

**EN:** Winter desktop overlay for Windows 10/11 (x64): snowdrifts on active windows, snow burst on minimize, storm with Santa sleigh resistance, mini snowplow, warm bokeh garland, gift pickup, Christmas tree, draggable tiered snowman, pre-launch update check, and system tray controls.

## Установка / Install
- **RU:**
  1. Скачайте `NySnow_Setup.exe` из раздела Releases.
  2. Запустите его и нажмите «СКАЧАТЬ И УСТАНОВИТЬ» — помощник сам скачает и запустит `NySnowDesktop.exe`.
  3. Вернуть скрытый виджет: `Ctrl + Shift + S`. Выход из режима лопатки: `Esc`.
- **EN:**
  1. Download `NySnow_Setup.exe` from Releases.
  2. Run it and click **DOWNLOAD & INSTALL** — the setup assistant fetches and launches `NySnowDesktop.exe`.
  3. Restore hidden widget: `Ctrl + Shift + S`. Exit shovel mode: `Esc`.

## Сборка из исходников / Build from source
```bash
pip install PyQt6 pyinstaller packaging
pyinstaller --noconfirm --clean --onefile --windowed --name "NySnowDesktop" nysnow_desktop_release.py
pyinstaller --noconfirm --clean --onefile --windowed --name "NySnow_Setup" setup_assistant.py
Обновления и конфигурация / Updates & Config
RU: Перед запуском приложение проверяет новые релизы на GitHub (с кэшем в update_check_cache.json и fallback в консоль). Конфиг nysnow_config.json создаётся автоматически рядом с .exe (поддерживает, в частности, fps_limit: 30 или 60). Если Windows SmartScreen предупредит о неподписанном файле, нажмите «Подробнее» → «Выполнить в любом случае».

EN: Before startup, the app checks GitHub Releases (cached in update_check_cache.json with a CLI fallback). nysnow_config.json is generated next to the executable (including fps_limit: 30 or 60). If Windows SmartScreen warns about an unsigned binary, click More info → Run anyway.

Developer: Finikovskiy (Yaroslav Finikovskiy)

Поддержка и баг-репорты / Support & Bug Reports
RU
Актуальный релиз: v3.3.3 (предыдущий хотфикс: v3.3.2-hotfix, коммит 77e584f).
Если нашёл баг, вылет или хочешь предложить фичу:

Сначала проверь вкладку Releases — возможно, проблема уже исправлена в свежем хотфиксе.

Создай Issue на GitHub (https://github.com/yarikfinik/NYsnow-desktop/issues) и укажи:

версию приложения и ОС (например, Windows 11 x64, NySnowDesktop.exe / NySnow_Setup.exe);

шаги воспроизведения;

ожидаемое и фактическое поведение;

лог/скриншот ошибки и при необходимости nysnow_config.json (без личных данных).

Быстрая связь / обратная связь:

Telegram: @yarikfinik


EN
Latest release: v3.3.3 (previous hotfix: v3.3.2-hotfix, commit 77e584f).
If you run into a bug, crash, or want to request a feature:

Check Releases first to make sure you are on the latest hotfix.

Open a GitHub Issue (https://github.com/yarikfinik/NYsnow-desktop/issues) with:

app version and OS (e.g., Windows 11 x64, NySnowDesktop.exe / NySnow_Setup.exe);

reproduction steps;

expected vs. actual behavior;

error log/screenshot and nysnow_config.json if relevant.

Direct contact / feedback:

Telegram: @yarikfinik

