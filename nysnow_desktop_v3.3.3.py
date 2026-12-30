import ctypes
from ctypes import wintypes
from datetime import datetime
import json
import math
import os
from pathlib import Path
import random
import subprocess
import sys
import threading
import urllib.request
import webbrowser
from prelaunch_updater import prelaunch_update_prompt

if not prelaunch_update_prompt("yarikfinik", "NYsnow-desktop", "v3.3.2-hotfix", gui=True):
    raise SystemExit(0)
if sys.platform == "win32":
    import winreg

from PyQt6.QtCore import QPointF, QRectF, Qt, QTimer
from PyQt6.QtGui import (
    QColor,
    QCursor,
    QFont,
    QIcon,
    QKeySequence,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPen,
    QPixmap,
    QRadialGradient,
    QShortcut,
)
from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMenu,
    QPushButton,
    QSlider,
    QSystemTrayIcon,
    QVBoxLayout,
    QWidget,
)

APP_TITLE = "NySnow Desktop"
APP_VERSION = "3.3.3"
AUTHOR_DISPLAY = "Finikovskiy"
SOCIAL_LINKS = [
    ("VK", "https://vk.ru/yarik_finikovskiy"),
    ("Telegram", "https://t.me/yarikfinik"),
    ("GitHub", "https://github.com/yarikfinik"),
]

AUTOSTART_REG_PATH = r"Software\Microsoft\Windows\CurrentVersion\Run"
AUTOSTART_REG_NAME = "NySnowDesktop"
SHORTCUT_FILENAME = "NySnow Desktop.lnk"

I18N = {
    "ru": {
        "intro_title": f"❄ NySnow Desktop v{APP_VERSION}",
        "developer": "Разработчик",
        "about_label": "О приложении",
        "about_text": (
            "Зимний оверлей для рабочего стола: объёмные сугробы на окнах, "
            "снежный бабах при сворачивании окна, буря с сопротивлением саням Деда Мороза, "
            "мини-снегоход для расчистки сугробов, тёплое боке-свечение гирлянды, "
            "сбор подарков, ёлка, перетаскиваемый снеговик с выбором ярусов и размера, "
            "пингвин при сильном завале и трей."
        ),
        "widget_note": "Виджет можно скрыть в фон, но нельзя удалить из интерфейса.",
        "start_btn": "НАЧИНАЕМ",
        "check_updates": "Проверить обновления",
        "update_btn_short": "(↻)",
        "update_checking": "Проверяю обновления...",
        "update_avail": "Доступна версия {ver}!",
        "update_latest": "У вас последняя версия (v{ver})",
        "update_err": "Не удалось проверить обновления",
        "fps_label": "FPS:",
        "hide_btn": "Скрыть",
        "snow_on": "Снег: Вкл",
        "snow_off": "Снег: Выкл",
        "pause": "Пауза",
        "resume": "Продолжить",
        "contrast": "Контрастность снега: {val}%",
        "flakes": "Снежинок: {val}",
        "wind": "Ветер (буря): {val}%",
        "hq_label": "Графика:",
        "hq_low": "Обычный",
        "hq_med": "Реалистичный",
        "hq_ultra": "Ультра (сильный ПК)",
        "lang_label": "Язык:",
        "win_snow": "Сугробы на активном окне",
        "garland_win": "Гирлянда на активном окне",
        "bokeh_mode": "Тёплое боке на гирлянде",
        "ny_timer_toggle": "Таймер до Нового года",
        "night_tint": "Ночной оттенок снега",
        "cursor_vortex": "Вихрь от курсора",
        "aurora_ribbon": "Северное сияние вверху",
        "frost_sparkles": "Морозные искорки",
        "autostart_toggle": "Автозапуск при старте ПК",
        "shortcut_toggle": "Ярлык на рабочем столе",
        "autostart_on_msg": "Автозапуск включён",
        "autostart_off_msg": "Автозапуск выключен",
        "autostart_err_msg": "Не удалось изменить автозапуск",
        "shortcut_on_msg": "Ярлык создан на рабочем столе",
        "shortcut_off_msg": "Ярлык удалён с рабочего стола",
        "shortcut_err_msg": "Не удалось изменить ярлык",
        "shovel_off": "🧹 Лопатка: Выкл",
        "shovel_on": "🧹 Лопатка: Вкл",
        "plow_btn": "🚜 Снегоход",
        "plow_stop_btn": "🛑 Стоп",
        "plow_stopped_msg": "🚜 Снегоход остановлен",
        "sleigh_btn": "🎅 Сани",
        "tree_btn": "🎄 Ёлка",
        "snowman_btn": "⛄ Снеговик",
        "reset_btn": "Сброс",
        "toast_default": "Скрыть виджет · Ctrl+Shift+S вернуть",
        "tree_title": "🎄 Новогодняя ёлка",
        "gift_timer": "🎁 До подарка: {mm:02d}:{ss:02d}",
        "inv_label": "Украшение из запаса:",
        "hang_btn": "Прицепить на ветку",
        "take_off_btn": "Снять все",
        "craft_btn": "✨ Собрать украшение в мастерской (5 ❄)",
        "tree_info_default": "Клик по украшению на ёлке отправляет его в запас",
        "no_orn": "Нет выбранного украшения в запасе",
        "hung_msg": "Прицеплено: {name}",
        "sent_back_msg": "Отправлено в запас: {name}",
        "cleared_orn": "Украшения возвращены в запас",
        "need_pts": "Нужно {cost} ❄ (сейчас {pts})",
        "crafted_msg": "Собрано и прицеплено: {name}",
        "gift_opened": "Подарок собран! +{pts} ❄ и {items}",
        "boom_msg": "❄ БАБАХ! Сугроб накрыл окно снежным залпом",
        "start_boom_msg": "❄ ЗИМНИЙ БАБАХ! Снег запущен",
        "storm_msg": "🌪 Буря! Сани Деда Мороза идут напролом сквозь порывы",
        "plow_msg": "🚜 Мини-снегоход расчищает нижний сугроб",
        "penguin_clean_msg": "🐧 Сильный завал! Вышел пингвин расчистить снег (+2 ❄)",
        "snowman_title": "⛄ Редактор снеговика",
        "snowman_tiers": "Ярусов: {tiers}",
        "snowman_scale": "Размер снеговика: {val}%",
        "snowman_place_btn": "Поставить на сугроб",
        "snowman_clear_btn": "Убрать снеговика",
        "snowman_placed_msg": "⛄ Снеговик на сугробе — можно перетаскивать мышкой",
        "snowman_removed_msg": "⛄ Снеговик убран",
        "part_carrot": "🥕 Нос-морковка",
        "part_scarf": "🧣 Тёплый шарф",
        "part_hat": "🎩 Шляпа/шапка",
        "part_bucket": "🪣 Ведёрко",
        "part_buttons": "⚫ Пуговицы и глаза",
        "tray_show_widget": "Показать виджет",
        "tray_hide_widget": "Скрыть виджет",
        "tray_tree": "Открыть ёлку",
        "tray_snowman": "Редактор снеговика",
        "tray_sleigh": "Запустить сани",
        "tray_plow": "Запустить/стоп снегоход",
        "tray_clear": "Очистить снег",
        "tray_exit": "Выход",
        "tree_names": [
            "1. Лесная ель",
            "2. Пушистая снежная",
            "3. Морозная северная",
            "4. Серебристый иней",
            "5. Золотая праздничная",
            "6. Изумрудная глубокая",
            "7. Северное сияние",
            "8. Рубиновая зимняя",
            "9. Горная хвойная",
            "10. Новогодняя полночь",
        ],
        "orn_names": {
            "Красный шар": "Красный шар",
            "Золотой шар": "Золотой шар",
            "Синий шар": "Синий шар",
            "Изумрудный шар": "Изумрудный шар",
            "Розовый шар": "Розовый шар",
            "Золотая звезда": "Золотая звезда",
            "Серебряная звезда": "Серебряная звезда",
            "Красная мишура": "Красная мишура",
            "Золотая мишура": "Золотая мишура",
            "Серебряная мишура": "Серебряная мишура",
        },
    },
    "en": {
        "intro_title": f"❄ NySnow Desktop v{APP_VERSION}",
        "developer": "Developer",
        "about_label": "About",
        "about_text": (
            "Winter desktop overlay: snowdrifts on windows, snow blast when minimizing "
            "a window, storm with Santa sleigh resistance, mini snowplow, warm bokeh garland, "
            "gift pickup, tree, draggable tiered snowman, deep-drift penguin, and tray."
        ),
        "widget_note": "The widget can be hidden to background, but cannot be removed from UI.",
        "start_btn": "LET'S GO",
        "check_updates": "Check for updates",
        "update_btn_short": "(↻)",
        "update_checking": "Checking for updates...",
        "update_avail": "Update available: {ver}!",
        "update_latest": "Up to date (v{ver})",
        "update_err": "Update check failed",
        "fps_label": "FPS:",
        "hide_btn": "Hide",
        "snow_on": "Snow: On",
        "snow_off": "Snow: Off",
        "pause": "Pause",
        "resume": "Resume",
        "contrast": "Snow contrast: {val}%",
        "flakes": "Flakes: {val}",
        "wind": "Wind (storm): {val}%",
        "hq_label": "Graphics:",
        "hq_low": "Standard",
        "hq_med": "Realistic",
        "hq_ultra": "Ultra (Strong PC)",
        "lang_label": "Language:",
        "win_snow": "Snowdrifts on active window",
        "garland_win": "Garland on active window",
        "bokeh_mode": "Warm bokeh garland",
        "ny_timer_toggle": "New Year countdown",
        "night_tint": "Night snow tint",
        "cursor_vortex": "Cursor vortex",
        "aurora_ribbon": "Top aurora ribbon",
        "frost_sparkles": "Frost sparkles",
        "autostart_toggle": "Run on Windows startup",
        "shortcut_toggle": "Desktop shortcut",
        "autostart_on_msg": "Autostart enabled",
        "autostart_off_msg": "Autostart disabled",
        "autostart_err_msg": "Failed to change autostart",
        "shortcut_on_msg": "Desktop shortcut created",
        "shortcut_off_msg": "Desktop shortcut removed",
        "shortcut_err_msg": "Failed to update shortcut",
        "shovel_off": "🧹 Shovel: Off",
        "shovel_on": "🧹 Shovel: On",
        "plow_btn": "🚜 Snowplow",
        "plow_stop_btn": "🛑 Stop",
        "plow_stopped_msg": "🚜 Snowplow stopped",
        "sleigh_btn": "🎅 Sleigh",
        "tree_btn": "🎄 Tree",
        "snowman_btn": "⛄ Snowman",
        "reset_btn": "Clear",
        "toast_default": "Hide widget · Ctrl+Shift+S to restore",
        "tree_title": "🎄 Christmas Tree",
        "gift_timer": "🎁 Next gift: {mm:02d}:{ss:02d}",
        "inv_label": "Ornament from stash:",
        "hang_btn": "Hang on branch",
        "take_off_btn": "Remove all",
        "craft_btn": "✨ Craft ornament in workshop (5 ❄)",
        "tree_info_default": "Click any ornament on the tree to send it to stash",
        "no_orn": "No ornament selected in stash",
        "hung_msg": "Hung: {name}",
        "sent_back_msg": "Sent to stash: {name}",
        "cleared_orn": "Ornaments returned to stash",
        "need_pts": "Need {cost} ❄ (have {pts})",
        "crafted_msg": "Crafted & hung: {name}",
        "gift_opened": "Gift collected! +{pts} ❄ and {items}",
        "boom_msg": "❄ BOOM! Snowdrift burst off the window",
        "start_boom_msg": "❄ WINTER BLAST! Snow activated",
        "storm_msg": "🌪 Storm! Santa's sleigh pushes through strong gusts",
        "plow_msg": "🚜 Mini snowplow clearing the bottom drift",
        "penguin_clean_msg": "🐧 Heavy snowdrift! Penguin cleared the snow (+2 ❄)",
        "snowman_title": "⛄ Snowman Builder",
        "snowman_tiers": "Tiers: {tiers}",
        "snowman_scale": "Snowman size: {val}%",
        "snowman_place_btn": "Place on snowdrift",
        "snowman_clear_btn": "Remove snowman",
        "snowman_placed_msg": "⛄ Snowman placed — drag it across snowdrifts",
        "snowman_removed_msg": "⛄ Snowman removed",
        "part_carrot": "🥕 Carrot nose",
        "part_scarf": "🧣 Cozy scarf",
        "part_hat": "🎩 Hat / beanie",
        "part_bucket": "🪣 Little bucket",
        "part_buttons": "⚫ Buttons & eyes",
        "tray_show_widget": "Show widget",
        "tray_hide_widget": "Hide widget",
        "tray_tree": "Open Christmas tree",
        "tray_snowman": "Snowman builder",
        "tray_sleigh": "Launch sleigh",
        "tray_plow": "Start/stop snowplow",
        "tray_clear": "Clear snow",
        "tray_exit": "Exit",
        "tree_names": [
            "1. Forest Spruce",
            "2. Fluffy Snow Spruce",
            "3. Northern Frost",
            "4. Silver Hoarfrost",
            "5. Golden Festive",
            "6. Deep Emerald",
            "7. Northern Aurora",
            "8. Ruby Winter",
            "9. Alpine Pine",
            "10. New Year Midnight",
        ],
        "orn_names": {
            "Красный шар": "Red Bauble",
            "Золотой шар": "Gold Bauble",
            "Синий шар": "Blue Bauble",
            "Изумрудный шар": "Emerald Bauble",
            "Розовый шар": "Pink Bauble",
            "Золотая звезда": "Gold Star",
            "Серебряная звезда": "Silver Star",
            "Красная мишура": "Red Tinsel",
            "Золотая мишура": "Gold Tinsel",
            "Серебряная мишура": "Silver Tinsel",
        },
    },
}


def _runtime_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def _app_launch_target() -> tuple[str, str]:
    """Возвращает (executable, arguments) для автозапуска и ярлыка."""
    if getattr(sys, "frozen", False):
        return str(Path(sys.executable).resolve()), ""
    script_path = str(Path(__file__).resolve())
    return str(Path(sys.executable).resolve()), f'"{script_path}"'


def _desktop_shortcut_path() -> Path:
    return Path.home() / "Desktop" / SHORTCUT_FILENAME


def is_autostart_enabled() -> bool:
    if sys.platform != "win32":
        return False
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, AUTOSTART_REG_PATH, 0, winreg.KEY_READ) as key:
            winreg.QueryValueEx(key, AUTOSTART_REG_NAME)
            return True
    except OSError:
        return False


def set_autostart_enabled(enabled: bool) -> bool:
    if sys.platform != "win32":
        return False
    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, AUTOSTART_REG_PATH, 0, winreg.KEY_SET_VALUE
        ) as key:
            if enabled:
                exe, args = _app_launch_target()
                cmd = f'"{exe}" {args}'.strip()
                winreg.SetValueEx(key, AUTOSTART_REG_NAME, 0, winreg.REG_SZ, cmd)
            else:
                try:
                    winreg.DeleteValue(key, AUTOSTART_REG_NAME)
                except FileNotFoundError:
                    pass
        return True
    except OSError:
        return False


def has_desktop_shortcut() -> bool:
    return _desktop_shortcut_path().exists()


def set_desktop_shortcut(enabled: bool) -> bool:
    shortcut_path = _desktop_shortcut_path()
    try:
        if not enabled:
            if shortcut_path.exists():
                shortcut_path.unlink()
            return True

        if sys.platform != "win32":
            return False

        exe, args = _app_launch_target()
        workdir = str(_runtime_base_dir())
        ps_script = (
            "$ws = New-Object -ComObject WScript.Shell; "
            f"$s = $ws.CreateShortcut('{shortcut_path}'); "
            f"$s.TargetPath = '{exe}'; "
            f"$s.Arguments = '{args}'; "
            f"$s.WorkingDirectory = '{workdir}'; "
            f"$s.Description = '{APP_TITLE}'; "
            "$s.Save()"
        )
        creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        res = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_script],
            capture_output=True,
            timeout=10,
            creationflags=creationflags,
        )
        return res.returncode == 0 and shortcut_path.exists()
    except Exception:
        return False


CONFIG_PATH = _runtime_base_dir() / "nysnow_config.json"


def load_overlay_config() -> dict:
    defaults = {
        "show_ny_timer": True,
        "ny_timer_pos": [20.0, 18.0],
        "ny_timer_expanded": False,
        "night_tint": True,
        "cursor_vortex": True,
        "aurora_ribbon": True,
        "frost_sparkles": True,
        "lang": "ru",
        "fps_limit": 60,
    }
    try:
        if CONFIG_PATH.exists():
            data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                defaults.update(data)
    except Exception:
        pass
    return defaults


def save_overlay_config(cfg: dict):
    try:
        CONFIG_PATH.write_text(
            json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    except Exception:
        pass


def format_new_year_countdown(now: datetime | None = None, lang: str = "ru") -> str:
    now = now or datetime.now()
    target = datetime(now.year + 1, 1, 1, 0, 0, 0)
    rem_sec = max(0, int((target - now).total_seconds()))
    days, rem = divmod(rem_sec, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, seconds = divmod(rem, 60)
    if lang == "en":
        return f"NY: {days}d {hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"До НГ: {days}д {hours:02d}:{minutes:02d}:{seconds:02d}"


def _make_soft_flake_pixmap(size: int, kind: int, tint: QColor) -> QPixmap:
    """Генерирует мягкий пререндеренный спрайт снежинки (боке-ореол, дендрит или кристалл)."""
    pm = QPixmap(size, size)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    c = size * 0.5
    r = size * 0.46

    halo = QRadialGradient(QPointF(c, c), r)
    c0 = QColor(tint)
    c0.setAlpha(220 if kind == 0 else 145)
    c1 = QColor(tint)
    c1.setAlpha(75 if kind == 0 else 45)
    c2 = QColor(tint)
    c2.setAlpha(0)
    halo.setColorAt(0.0, c0)
    halo.setColorAt(0.55, c1)
    halo.setColorAt(1.0, c2)
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(halo)
    p.drawEllipse(QPointF(c, c), r, r)

    if kind == 1:
        p.setPen(
            QPen(
                QColor(255, 255, 255, 235),
                max(1.0, size * 0.055),
                Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap,
            )
        )
        for i in range(6):
            ang = i * (math.pi / 3.0)
            dx, dy = math.cos(ang), math.sin(ang)
            p.drawLine(QPointF(c, c), QPointF(c + dx * r * 0.78, c + dy * r * 0.78))
            bx, by = c + dx * r * 0.48, c + dy * r * 0.48
            for s in (-1.0, 1.0):
                b_ang = ang + s * 0.62
                p.drawLine(
                    QPointF(bx, by),
                    QPointF(
                        bx + math.cos(b_ang) * r * 0.27,
                        by + math.sin(b_ang) * r * 0.27,
                    ),
                )
    elif kind == 2:
        p.setPen(
            QPen(
                QColor(242, 249, 255, 210),
                max(0.9, size * 0.045),
                Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap,
            )
        )
        for i in range(6):
            ang = i * (math.pi / 3.0)
            p.drawLine(
                QPointF(c - math.cos(ang) * r * 0.62, c - math.sin(ang) * r * 0.62),
                QPointF(c + math.cos(ang) * r * 0.62, c + math.sin(ang) * r * 0.62),
            )
        core = QRadialGradient(QPointF(c - r * 0.12, c - r * 0.12), r * 0.36)
        core.setColorAt(0.0, QColor(255, 255, 255, 255))
        core.setColorAt(1.0, QColor(225, 240, 255, 0))
        p.setBrush(core)
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QPointF(c, c), r * 0.36, r * 0.36)

    p.end()
    return pm


def build_flake_sprite_bank() -> dict[tuple[int, int], QPixmap]:
    """Кэш спрайтов: (layer_idx: 0..2, kind: 0..2) -> QPixmap."""
    bank: dict[tuple[int, int], QPixmap] = {}
    layer_sizes = (12, 20, 30)
    layer_tints = (
        QColor("#dcebfa"),
        QColor("#eef6ff"),
        QColor("#ffffff"),
    )
    for layer_idx, (sz, tint) in enumerate(zip(layer_sizes, layer_tints)):
        for kind in (0, 1, 2):
            bank[(layer_idx, kind)] = _make_soft_flake_pixmap(sz, kind, tint)
    return bank


user32 = ctypes.windll.user32
dwmapi = ctypes.windll.dwmapi

GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x00080000
WS_EX_TRANSPARENT = 0x00000020
WS_EX_TOOLWINDOW = 0x00000080
WS_EX_NOACTIVATE = 0x08000000
SWP_NOSIZE = 0x0001
SWP_NOMOVE = 0x0002
SWP_NOZORDER = 0x0004
SWP_FRAMECHANGED = 0x0020
DWMWA_EXTENDED_FRAME_BOUNDS = 9
DWMWA_CLOAKED = 14

BULB_COLORS = [
    QColor("#ff453a"),
    QColor("#30d158"),
    QColor("#ffd60a"),
    QColor("#64d2ff"),
    QColor("#ff6482"),
]

BOKEH_COLORS = [
    QColor("#ff9f0a"),
    QColor("#ffd60a"),
    QColor("#ff6b35"),
    QColor("#ffe8a3"),
]

TREE_STYLES = [
    ("#0f3d1e", "#1e6936", "#59b877", False),
    ("#15452b", "#29734a", "#d8f3ff", True),
    ("#10355c", "#1d609e", "#82caff", True),
    ("#2d3b45", "#4f6778", "#e8f1f8", True),
    ("#5c4304", "#9e770c", "#ffe28a", False),
    ("#09362b", "#11614d", "#5cf2cf", False),
    ("#1b225e", "#3646a8", "#a89cff", True),
    ("#4a1222", "#7d1f3a", "#ff8fa8", False),
    ("#1e3f1b", "#356e2e", "#bce3b5", True),
    ("#121926", "#23324a", "#78d2c8", True),
]

ORNAMENT_PALETTE = [
    ("Красный шар", "ball", "#ff3b30"),
    ("Золотой шар", "ball", "#ffd60a"),
    ("Синий шар", "ball", "#0a84ff"),
    ("Изумрудный шар", "ball", "#30d158"),
    ("Розовый шар", "ball", "#ff6482"),
    ("Золотая звезда", "star", "#ffe600"),
    ("Серебряная звезда", "star", "#e2e8f0"),
    ("Красная мишура", "tinsel", "#ff453a"),
    ("Золотая мишура", "tinsel", "#ffd60a"),
    ("Серебряная мишура", "tinsel", "#cbd5e1"),
]

TREE_TIERS = [
    (0.16, 0.44, 0.14),
    (0.32, 0.63, 0.23),
    (0.49, 0.82, 0.32),
]


def create_app_icon() -> QIcon:
    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QColor("#1c273b"))
    p.drawRoundedRect(QRectF(1, 1, 30, 30), 8, 8)
    p.setPen(QPen(QColor("#82d4ff"), 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    p.drawLine(QPointF(16, 6), QPointF(16, 26))
    p.drawLine(QPointF(6, 16), QPointF(26, 16))
    p.drawLine(QPointF(9, 9), QPointF(23, 23))
    p.drawLine(QPointF(23, 9), QPointF(9, 23))
    p.end()
    return QIcon(pm)


class Surface:
    """Поверхность (верх активного окна или нижняя полоса экрана)."""

    __slots__ = ("key", "x1", "x2", "y", "bins", "step", "has_garland")

    def __init__(
        self,
        key: int,
        x1: int,
        x2: int,
        y: int,
        step: int = 10,
        has_garland: bool = True,
    ):
        self.key = key
        self.x1 = x1
        self.x2 = x2
        self.y = y
        self.step = step
        count = max(2, (x2 - x1) // step + 1)
        self.bins = [0.0] * count
        self.has_garland = has_garland

    def update_bounds(self, x1: int, x2: int, y: int):
        new_count = max(2, (x2 - x1) // self.step + 1)
        if new_count != len(self.bins):
            old = self.bins
            resized = [0.0] * new_count
            for i in range(min(len(old), new_count)):
                resized[i] = old[i]
            self.bins = resized
        self.x1 = x1
        self.x2 = x2
        self.y = y

    def height_at(self, world_x: float) -> float:
        if not self.bins:
            return 0.0
        idx = int((world_x - self.x1) // self.step)
        idx = max(0, min(len(self.bins) - 1, idx))
        return float(self.bins[idx])

    def total_snow(self) -> float:
        return float(sum(self.bins))

    def deposit(self, world_x: float, amount: float = 1.0, max_height: float = 16.0):
        idx = int((world_x - self.x1) // self.step)
        n = len(self.bins)
        if 0 <= idx < n:
            self.bins[idx] = min(max_height, self.bins[idx] + amount)
            if idx > 0:
                self.bins[idx - 1] = min(max_height, self.bins[idx - 1] + amount * 0.45)
            if idx + 1 < n:
                self.bins[idx + 1] = min(max_height, self.bins[idx + 1] + amount * 0.45)

    def brush_range(self, wx1: float, wx2: float) -> float:
        i1 = max(0, int((wx1 - self.x1) // self.step))
        i2 = min(len(self.bins) - 1, int((wx2 - self.x1) // self.step))
        cleared = 0.0
        for i in range(i1, i2 + 1):
            cleared += self.bins[i]
            self.bins[i] = 0.0
        return cleared


def get_active_window_top(
    ignore_hwnds: set[int], screen_w: int, screen_h: int
) -> tuple[int, int, int, int] | None:
    hwnd = user32.GetForegroundWindow()
    if not hwnd or hwnd in ignore_hwnds:
        return None
    if not user32.IsWindowVisible(hwnd) or user32.IsIconic(hwnd):
        return None

    cloaked = wintypes.DWORD(0)
    dwmapi.DwmGetWindowAttribute(
        hwnd, DWMWA_CLOAKED, ctypes.byref(cloaked), ctypes.sizeof(cloaked)
    )
    if cloaked.value != 0:
        return None

    rect = wintypes.RECT()
    res = dwmapi.DwmGetWindowAttribute(
        hwnd, DWMWA_EXTENDED_FRAME_BOUNDS, ctypes.byref(rect), ctypes.sizeof(rect)
    )
    if res != 0:
        user32.GetWindowRect(hwnd, ctypes.byref(rect))

    w = rect.right - rect.left
    h = rect.bottom - rect.top
    if w < 220 or h < 140:
        return None

    if (
        rect.left <= 0
        and rect.top <= 0
        and rect.right >= screen_w
        and rect.bottom >= screen_h - 48
    ):
        return None

    x1 = max(4, rect.left)
    x2 = min(screen_w - 4, rect.right)
    top_y = rect.top
    if x2 - x1 < 200 or top_y < 4 or top_y > screen_h - 120:
        return None

    return (hwnd, x1, x2, top_y)


def _branch_half_width_at_y(ny: float) -> float:
    for top_f, bot_f, half_w_f in TREE_TIERS:
        if top_f <= ny <= bot_f:
            span_y = max(0.02, bot_f - top_f)
            progress = (ny - top_f) / span_y
            return max(0.02, half_w_f * progress * 0.78)
    return 0.08


class ChristmasTreeWidget(QWidget):
    """Окно новогодней ёлки: клик по украшению отправляет его в запас, RU/EN, таймер."""

    def __init__(self, on_status_message=None, lang: str = "ru"):
        super().__init__()
        self.on_status_message = on_status_message
        self.lang = lang if lang in I18N else "ru"

        self.setWindowTitle(f"{APP_TITLE} — Tree")
        self.setWindowIcon(create_app_icon())
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(336, 480)

        avail = QApplication.primaryScreen().availableGeometry()
        self.move(avail.right() - 640, avail.bottom() - 500)

        self.tree_index = 0
        self.snow_points = 10
        self.last_gift_seconds = 300
        self.inventory: dict[str, int] = {
            "Красный шар": 2,
            "Золотой шар": 2,
            "Золотая звезда": 1,
            "Золотая мишура": 1,
        }
        self.placed_ornaments: list[tuple[str, str, str, float, float]] = []
        self._orn_hitboxes: list[tuple[int, float, float, float]] = []
        self._seed_initial_ornaments()

        self._drag_pos = None
        self._build_ui()
        self.set_language(self.lang)
        self._refresh_ui()

    def _t(self, key: str, **kwargs):
        val = I18N[self.lang][key]
        if isinstance(val, str) and kwargs:
            return val.format(**kwargs)
        return val

    def _orn_label(self, internal_name: str) -> str:
        return self._t("orn_names").get(internal_name, internal_name)

    def set_language(self, lang: str):
        if lang not in I18N:
            return
        self.lang = lang
        cur_tree = self.tree_combo.currentIndex()
        self.tree_title_lbl.setText(self._t("tree_title"))
        self.set_gift_countdown_seconds(self.last_gift_seconds)
        self.tree_combo.blockSignals(True)
        self.tree_combo.clear()
        for name in self._t("tree_names"):
            self.tree_combo.addItem(name)
        if 0 <= cur_tree < self.tree_combo.count():
            self.tree_combo.setCurrentIndex(cur_tree)
        self.tree_combo.blockSignals(False)
        self.inv_title_lbl.setText(self._t("inv_label"))
        self.hang_btn.setText(self._t("hang_btn"))
        self.clear_orn_btn.setText(self._t("take_off_btn"))
        self.craft_btn.setText(self._t("craft_btn"))
        self.info_lbl.setText(self._t("tree_info_default"))
        self._refresh_ui()

    def _seed_initial_ornaments(self):
        defaults = [
            ("Красный шар", 0.45, 0.38),
            ("Золотой шар", 0.56, 0.54),
            ("Золотая звезда", 0.50, 0.14),
            ("Золотая мишура", 0.50, 0.57),
        ]
        for name, nx, ny in defaults:
            meta = next((m for m in ORNAMENT_PALETTE if m[0] == name), None)
            if meta:
                self.placed_ornaments.append((meta[0], meta[1], meta[2], nx, ny))

    def _build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)

        card = QFrame()
        card.setObjectName("treeCard")
        card.setStyleSheet(
            """
            QFrame#treeCard {
                background-color: rgba(17, 22, 32, 248);
                border: 1px solid rgba(140, 205, 255, 52);
                border-radius: 14px;
            }
            QLabel {
                color: #f2f4f8;
                font-family: 'Segoe UI';
                font-size: 12px;
            }
            QComboBox {
                background-color: rgba(255, 255, 255, 22);
                color: #ffffff;
                border: 1px solid rgba(255, 255, 255, 28);
                border-radius: 7px;
                padding: 4px 8px;
                font-family: 'Segoe UI';
                font-size: 12px;
            }
            QPushButton {
                background-color: rgba(255, 255, 255, 22);
                color: #ffffff;
                border: 1px solid rgba(255, 255, 255, 28);
                border-radius: 7px;
                padding: 5px 8px;
                font-family: 'Segoe UI';
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 38);
            }
            QPushButton#accent {
                background-color: #2f7cf6;
                border: none;
            }
            QPushButton#accent:hover {
                background-color: #468dff;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(6)

        top_bar = QHBoxLayout()
        self.tree_title_lbl = QLabel(self._t("tree_title"))
        self.tree_title_lbl.setStyleSheet("font-size: 13px; font-weight: 600;")
        top_bar.addWidget(self.tree_title_lbl)
        self.points_lbl = QLabel("❄ 10")
        self.points_lbl.setStyleSheet("color: #90caf9; font-weight: 600;")
        top_bar.addWidget(self.points_lbl)
        top_bar.addStretch()

        close_btn = QPushButton("✕")
        close_btn.setFixedSize(24, 22)
        close_btn.clicked.connect(self.hide)
        top_bar.addWidget(close_btn)
        layout.addLayout(top_bar)

        self.gift_timer_lbl = QLabel("🎁 До подарка: 05:00")
        self.gift_timer_lbl.setStyleSheet(
            "color: #ffd60a; font-size: 11px; font-weight: 600;"
        )
        layout.addWidget(self.gift_timer_lbl)

        self.tree_combo = QComboBox()
        for name in self._t("tree_names"):
            self.tree_combo.addItem(name)
        self.tree_combo.currentIndexChanged.connect(self._on_tree_changed)
        layout.addWidget(self.tree_combo)

        self.canvas_area = QWidget()
        self.canvas_area.setMinimumHeight(225)
        self.canvas_area.setCursor(Qt.CursorShape.PointingHandCursor)
        self.canvas_area.paintEvent = self._paint_tree
        self.canvas_area.mousePressEvent = self._on_canvas_click
        layout.addWidget(self.canvas_area)

        self.inv_title_lbl = QLabel(self._t("inv_label"))
        layout.addWidget(self.inv_title_lbl)
        self.inv_combo = QComboBox()
        layout.addWidget(self.inv_combo)

        row_hang = QHBoxLayout()
        self.hang_btn = QPushButton(self._t("hang_btn"))
        self.hang_btn.setObjectName("accent")
        self.hang_btn.clicked.connect(self.hang_selected_ornament)
        row_hang.addWidget(self.hang_btn)

        self.clear_orn_btn = QPushButton(self._t("take_off_btn"))
        self.clear_orn_btn.clicked.connect(self.clear_ornaments)
        row_hang.addWidget(self.clear_orn_btn)
        layout.addLayout(row_hang)

        self.craft_btn = QPushButton(self._t("craft_btn"))
        self.craft_btn.clicked.connect(self.craft_ornament)
        layout.addWidget(self.craft_btn)

        self.info_lbl = QLabel(self._t("tree_info_default"))
        self.info_lbl.setStyleSheet("color: #b0bec5; font-size: 11px;")
        layout.addWidget(self.info_lbl)

        outer.addWidget(card)

    def _on_canvas_click(self, event):
        if event.button() != Qt.MouseButton.LeftButton:
            return
        pos = event.position()
        mx, my = float(pos.x()), float(pos.y())
        for idx in range(len(self._orn_hitboxes) - 1, -1, -1):
            orn_idx, hx, hy, rad = self._orn_hitboxes[idx]
            if 0 <= orn_idx < len(self.placed_ornaments):
                if math.hypot(mx - hx, my - hy) <= rad:
                    name, _, _, _, _ = self.placed_ornaments.pop(orn_idx)
                    self.inventory[name] = self.inventory.get(name, 0) + 1
                    self._refresh_ui()
                    self.canvas_area.update()
                    msg = self._t("sent_back_msg", name=self._orn_label(name))
                    self.info_lbl.setText(msg)
                    if callable(self.on_status_message):
                        self.on_status_message(msg)
                    return

    def set_gift_countdown_seconds(self, seconds_left: int):
        sec = max(0, int(seconds_left))
        self.last_gift_seconds = sec
        self.gift_timer_lbl.setText(
            self._t("gift_timer", mm=sec // 60, ss=sec % 60)
        )

    def grant_gift_items(
        self, count: int = 2, bonus_pts: int = 3, specific_orn: str | None = None
    ):
        self.snow_points += max(0, bonus_pts)
        picked: list[str] = []
        if specific_orn:
            self.inventory[specific_orn] = self.inventory.get(specific_orn, 0) + 1
            picked.append(self._orn_label(specific_orn))
            count = max(0, count - 1)
        for _ in range(count):
            name, _, _ = random.choice(ORNAMENT_PALETTE)
            self.inventory[name] = self.inventory.get(name, 0) + 1
            picked.append(self._orn_label(name))
        self._refresh_ui()
        msg = self._t("gift_opened", pts=bonus_pts, items=", ".join(picked))
        self.info_lbl.setText(msg)
        if callable(self.on_status_message):
            self.on_status_message(msg)

    def craft_ornament(self):
        cost = 5
        if self.snow_points < cost:
            self.info_lbl.setText(self._t("need_pts", cost=cost, pts=self.snow_points))
            return
        self.snow_points -= cost
        name, kind, color_hex = random.choice(ORNAMENT_PALETTE)
        self.inventory[name] = self.inventory.get(name, 0) + 1
        self._place_on_tree(name, kind, color_hex)
        self._refresh_ui()
        self.info_lbl.setText(self._t("crafted_msg", name=self._orn_label(name)))

    def _place_on_tree(self, name: str, kind: str, color_hex: str):
        if kind == "star":
            nx, ny = 0.50, 0.14
        elif kind == "tinsel":
            nx, ny = 0.50, random.choice([0.41, 0.59, 0.77])
        else:
            top_f, bot_f, half_w_f = random.choice(TREE_TIERS)
            ny = random.uniform(top_f + (bot_f - top_f) * 0.35, bot_f - 0.025)
            progress = (ny - top_f) / max(0.02, bot_f - top_f)
            max_offset = max(0.015, half_w_f * progress * 0.72)
            nx = 0.50 + random.uniform(-max_offset, max_offset)

        self.placed_ornaments.append((name, kind, color_hex, nx, ny))
        self.canvas_area.update()

    def hang_selected_ornament(self):
        name = self.inv_combo.currentData()
        if not name or self.inventory.get(name, 0) <= 0:
            self.info_lbl.setText(self._t("no_orn"))
            return
        meta = next((m for m in ORNAMENT_PALETTE if m[0] == name), None)
        if not meta:
            return
        self.inventory[name] -= 1
        self._place_on_tree(meta[0], meta[1], meta[2])
        self._refresh_ui()
        self.info_lbl.setText(self._t("hung_msg", name=self._orn_label(name)))

    def clear_ornaments(self):
        for name, _, _, _, _ in self.placed_ornaments:
            self.inventory[name] = self.inventory.get(name, 0) + 1
        self.placed_ornaments.clear()
        self._refresh_ui()
        self.canvas_area.update()
        self.info_lbl.setText(self._t("cleared_orn"))

    def _on_tree_changed(self, idx: int):
        self.tree_index = idx
        self.canvas_area.update()

    def _refresh_ui(self):
        self.points_lbl.setText(f"❄ {self.snow_points}")
        current_name = self.inv_combo.currentData()
        self.inv_combo.blockSignals(True)
        self.inv_combo.clear()
        for name, _, _ in ORNAMENT_PALETTE:
            qty = self.inventory.get(name, 0)
            if qty > 0:
                self.inv_combo.addItem(f"{self._orn_label(name)} (x{qty})", name)
        if current_name:
            idx = self.inv_combo.findData(current_name)
            if idx >= 0:
                self.inv_combo.setCurrentIndex(idx)
        self.inv_combo.blockSignals(False)

    def _draw_star_shape(
        self, p: QPainter, cx: float, cy: float, r_out: float, r_in: float
    ):
        star = QPainterPath()
        for i in range(10):
            ang = -math.pi / 2.0 + i * (math.pi / 5.0)
            rad = r_out if i % 2 == 0 else r_in
            px = cx + math.cos(ang) * rad
            py = cy + math.sin(ang) * rad
            if i == 0:
                star.moveTo(px, py)
            else:
                star.lineTo(px, py)
        star.closeSubpath()
        p.drawPath(star)

    def _paint_tree(self, _event):
        p = QPainter(self.canvas_area)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        self._orn_hitboxes.clear()

        w = float(self.canvas_area.width())
        h = float(self.canvas_area.height())
        hex_dark, hex_light, hex_hi, snowy = TREE_STYLES[self.tree_index]
        c_dark = QColor(hex_dark)
        c_light = QColor(hex_light)
        c_hi = QColor(hex_hi)

        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(0, 0, 0, 105))
        p.drawEllipse(QPointF(w * 0.50, h * 0.91), w * 0.25, 6.5)

        trunk_grad = QLinearGradient(w * 0.44, 0, w * 0.56, 0)
        trunk_grad.setColorAt(0.0, QColor("#362019"))
        trunk_grad.setColorAt(0.45, QColor("#754c3b"))
        trunk_grad.setColorAt(1.0, QColor("#2c1913"))
        p.setBrush(trunk_grad)
        p.drawRoundedRect(QRectF(w * 0.445, h * 0.80, w * 0.11, h * 0.11), 4, 4)

        lobes_per_tier = [6, 8, 10]
        for (top_f, bot_f, half_w_f), lobes in zip(TREE_TIERS, lobes_per_tier):
            top_y = h * top_f
            bot_y = h * bot_f
            cx = w * 0.50
            span_x = w * half_w_f

            foliage_grad = QLinearGradient(cx - span_x, top_y, cx + span_x, bot_y)
            foliage_grad.setColorAt(0.0, c_dark.darker(115))
            foliage_grad.setColorAt(0.42, c_light)
            foliage_grad.setColorAt(1.0, c_dark.darker(130))

            branch = QPainterPath()
            branch.moveTo(cx, top_y)
            for i in range(lobes + 1):
                t = i / lobes
                px = cx + span_x * t
                py = (
                    top_y
                    + (bot_y - top_y) * t
                    + (math.sin(i * 2.5) * 3.6 if 0 < i < lobes else 0.0)
                )
                branch.lineTo(px, py)
            for i in range(lobes, -1, -1):
                t = i / lobes
                px = cx - span_x * t
                py = (
                    top_y
                    + (bot_y - top_y) * t
                    + (math.cos(i * 2.5) * 3.6 if 0 < i < lobes else 0.0)
                )
                branch.lineTo(px, py)
            branch.closeSubpath()

            p.setPen(QPen(c_dark.darker(140), 1.3))
            p.setBrush(foliage_grad)
            p.drawPath(branch)

            p.setPen(
                QPen(
                    QColor(c_hi.red(), c_hi.green(), c_hi.blue(), 95),
                    1.5,
                    Qt.PenStyle.SolidLine,
                    Qt.PenCapStyle.RoundCap,
                )
            )
            for b_idx in range(1, 5):
                frac = b_idx / 5.0
                by = top_y + (bot_y - top_y) * frac
                bw = span_x * frac * 0.65
                p.drawLine(QPointF(cx, by - 4.0), QPointF(cx - bw, by + 2.0))
                p.drawLine(QPointF(cx, by - 4.0), QPointF(cx + bw, by + 2.0))

            if snowy:
                cap = QPainterPath()
                cap.moveTo(cx, top_y)
                cap.quadTo(
                    cx - span_x * 0.25,
                    top_y + (bot_y - top_y) * 0.28,
                    cx - span_x * 0.58,
                    top_y + (bot_y - top_y) * 0.45,
                )
                cap.quadTo(
                    cx,
                    top_y + (bot_y - top_y) * 0.35,
                    cx + span_x * 0.58,
                    top_y + (bot_y - top_y) * 0.45,
                )
                cap.quadTo(
                    cx + span_x * 0.25,
                    top_y + (bot_y - top_y) * 0.28,
                    cx,
                    top_y,
                )
                p.setPen(Qt.PenStyle.NoPen)
                p.setBrush(QColor(244, 250, 255, 220))
                p.drawPath(cap)

        p.setPen(QPen(QColor("#ffb300"), 1.0))
        p.setBrush(QColor("#ffe600"))
        self._draw_star_shape(p, w * 0.50, h * 0.12, 10.5, 4.5)

        for idx, (_, kind, color_hex, nx, ny) in enumerate(self.placed_ornaments):
            col = QColor(color_hex)
            if kind == "tinsel":
                half_span = max(24.0, w * _branch_half_width_at_y(ny) * 0.92)
                cx_t = w * 0.50
                cy_t = h * ny
                tinsel_path = QPainterPath()
                tinsel_path.moveTo(cx_t - half_span, cy_t - 4.0)
                tinsel_path.quadTo(cx_t, cy_t + 7.5, cx_t + half_span, cy_t - 4.0)
                p.setPen(QPen(col, 3.8, Qt.PenStyle.DashDotLine, Qt.PenCapStyle.RoundCap))
                p.drawPath(tinsel_path)
                self._orn_hitboxes.append(
                    (idx, cx_t, cy_t + 1.0, max(22.0, half_span * 0.65))
                )
            elif kind == "star":
                ox = w * 0.50
                oy = h * ny
                p.setPen(QPen(col.darker(130), 0.9))
                p.setBrush(col)
                self._draw_star_shape(p, ox, oy, 7.2, 3.1)
                self._orn_hitboxes.append((idx, ox, oy, 13.0))
            else:
                safe_half = _branch_half_width_at_y(ny)
                clamped_nx = max(0.50 - safe_half, min(0.50 + safe_half, nx))
                ox = w * clamped_nx
                oy = h * ny
                p.setPen(QPen(QColor("#ffd60a"), 1.2))
                p.drawLine(QPointF(ox, oy - 7.5), QPointF(ox, oy - 4.5))
                ball_grad = QRadialGradient(QPointF(ox - 2.0, oy - 2.0), 6.5)
                ball_grad.setColorAt(0.0, col.lighter(155))
                ball_grad.setColorAt(0.65, col)
                ball_grad.setColorAt(1.0, col.darker(145))
                p.setPen(QPen(col.darker(140), 0.8))
                p.setBrush(ball_grad)
                p.drawEllipse(QPointF(ox, oy), 5.6, 5.6)
                self._orn_hitboxes.append((idx, ox, oy, 12.0))

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = (
                event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)

    def mouseReleaseEvent(self, _event):
        self._drag_pos = None


def paint_snowman_figure(
    p: QPainter,
    parts: dict,
    cx: float,
    base_y: float,
    scale: float = 0.85,
    tiers: int = 2,
):
    tiers = 3 if int(tiers) >= 3 else 2
    p.save()
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    p.translate(cx, base_y)
    p.scale(scale, scale)

    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QColor(0, 0, 0, 85))
    p.drawEllipse(QPointF(0, 1), 30.0 if tiers == 3 else 26.0, 5.0)

    body_grad = QRadialGradient(QPointF(-5, -18), 26)
    body_grad.setColorAt(0.0, QColor("#ffffff"))
    body_grad.setColorAt(0.75, QColor("#e3effa"))
    body_grad.setColorAt(1.0, QColor("#b9d1e8"))
    p.setPen(QPen(QColor("#b0c8df"), 1.0))
    p.setBrush(body_grad)

    if tiers == 3:
        p.drawEllipse(QPointF(0, -16), 23.0, 17.5)
        p.drawEllipse(QPointF(0, -39), 17.5, 13.5)
        head_y = -60.0
        arm_y = -41.0
        arm_span = 19.0
        scarf_y = -49.0
    else:
        p.drawEllipse(QPointF(0, -16), 21.0, 17.5)
        head_y = -42.0
        arm_y = -20.0
        arm_span = 19.0
        scarf_y = -32.0

    head_grad = QRadialGradient(QPointF(-4, head_y - 2), 17)
    head_grad.setColorAt(0.0, QColor("#ffffff"))
    head_grad.setColorAt(0.75, QColor("#e6f1fb"))
    head_grad.setColorAt(1.0, QColor("#bdd4ea"))
    p.setBrush(head_grad)
    p.drawEllipse(QPointF(0, head_y), 14.5, 13.0)

    p.setPen(QPen(QColor("#6d452a"), 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    p.drawLine(QPointF(-arm_span, arm_y), QPointF(-arm_span - 14, arm_y - 9))
    p.drawLine(QPointF(-arm_span - 9, arm_y - 6), QPointF(-arm_span - 15, arm_y - 2))
    p.drawLine(QPointF(arm_span, arm_y), QPointF(arm_span + 14, arm_y - 9))
    p.drawLine(QPointF(arm_span + 9, arm_y - 6), QPointF(arm_span + 15, arm_y - 2))

    if parts.get("buttons", True):
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor("#1e242d"))
        p.drawEllipse(QPointF(-4.5, head_y - 3), 2.0, 2.0)
        p.drawEllipse(QPointF(4.5, head_y - 3), 2.0, 2.0)
        p.drawEllipse(QPointF(0, -23), 2.1, 2.1)
        p.drawEllipse(QPointF(0, -16), 2.1, 2.1)
        p.drawEllipse(QPointF(0, -9), 2.1, 2.1)

    if parts.get("carrot", True):
        carrot = QPainterPath()
        carrot.moveTo(0, head_y)
        carrot.lineTo(13.5, head_y + 2.5)
        carrot.lineTo(0, head_y + 5.0)
        carrot.closeSubpath()
        p.setPen(QPen(QColor("#c65102"), 0.8))
        p.setBrush(QColor("#ff7b1c"))
        p.drawPath(carrot)

    if parts.get("scarf", True):
        p.setPen(QPen(QColor("#991b1b"), 1.0))
        p.setBrush(QColor("#ef4444"))
        p.drawRoundedRect(QRectF(-13, scarf_y, 26, 6), 3, 3)
        p.drawRoundedRect(QRectF(5, scarf_y + 4, 6, 12), 2.5, 2.5)

    if parts.get("hat", True):
        p.setPen(QPen(QColor("#1e293b"), 1.0))
        p.setBrush(QColor("#2563eb"))
        p.drawRoundedRect(QRectF(-15, head_y - 13, 30, 5), 2.5, 2.5)
        p.drawRoundedRect(QRectF(-10, head_y - 26, 20, 14), 5, 5)
        p.setBrush(QColor("#ffffff"))
        p.drawEllipse(QPointF(10, head_y - 23), 4.0, 4.0)
    elif parts.get("bucket", False):
        p.setPen(QPen(QColor("#475569"), 1.0))
        p.setBrush(QColor("#94a3b8"))
        bucket = QPainterPath()
        bucket.moveTo(-11, head_y - 23)
        bucket.lineTo(11, head_y - 23)
        bucket.lineTo(8.5, head_y - 11)
        bucket.lineTo(-8.5, head_y - 11)
        bucket.closeSubpath()
        p.drawPath(bucket)

    p.restore()


class SnowmanBuilderWidget(QWidget):
    """Окно конструктора снеговика с выбором ярусов, масштаба, деталей и размещением на сугробе."""

    def __init__(
        self, on_place_snowman, on_remove_snowman, on_status_message=None, lang: str = "ru"
    ):
        super().__init__()
        self.on_place_snowman = on_place_snowman
        self.on_remove_snowman = on_remove_snowman
        self.on_status_message = on_status_message
        self.lang = lang if lang in I18N else "ru"

        self.setWindowTitle(f"{APP_TITLE} — Snowman")
        self.setWindowIcon(create_app_icon())
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(310, 455)

        avail = QApplication.primaryScreen().availableGeometry()
        self.move(avail.right() - 965, avail.bottom() - 475)

        self.parts = {
            "carrot": True,
            "scarf": True,
            "hat": True,
            "bucket": False,
            "buttons": True,
        }
        self.tiers = 2
        self.scale_pct = 85
        self._drag_pos = None
        self._build_ui()
        self.set_language(self.lang)

    def _t(self, key: str, **kwargs):
        val = I18N[self.lang][key]
        if isinstance(val, str) and kwargs:
            return val.format(**kwargs)
        return val

    def get_config(self) -> dict:
        return {
            "parts": dict(self.parts),
            "tiers": int(self.tiers),
            "scale": max(0.55, min(1.55, self.scale_pct / 100.0)),
        }

    def set_language(self, lang: str):
        if lang not in I18N:
            return
        self.lang = lang
        self.title_lbl.setText(self._t("snowman_title"))
        self.tiers_btn.setText(self._t("snowman_tiers", tiers=self.tiers))
        self.scale_lbl.setText(self._t("snowman_scale", val=self.scale_pct))
        self.cb_carrot.setText(self._t("part_carrot"))
        self.cb_scarf.setText(self._t("part_scarf"))
        self.cb_hat.setText(self._t("part_hat"))
        self.cb_bucket.setText(self._t("part_bucket"))
        self.cb_buttons.setText(self._t("part_buttons"))
        self.place_btn.setText(self._t("snowman_place_btn"))
        self.clear_btn.setText(self._t("snowman_clear_btn"))

    def _build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)

        card = QFrame()
        card.setObjectName("smCard")
        card.setStyleSheet(
            """
            QFrame#smCard {
                background-color: rgba(18, 23, 34, 248);
                border: 1px solid rgba(140, 205, 255, 52);
                border-radius: 14px;
            }
            QLabel {
                color: #f2f4f8;
                font-family: 'Segoe UI';
                font-size: 12px;
            }
            QCheckBox {
                color: #dce5f2;
                font-family: 'Segoe UI';
                font-size: 12px;
                spacing: 6px;
            }
            QPushButton {
                background-color: rgba(255, 255, 255, 22);
                color: #ffffff;
                border: 1px solid rgba(255, 255, 255, 28);
                border-radius: 7px;
                padding: 6px 8px;
                font-family: 'Segoe UI';
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 38);
            }
            QPushButton#accent {
                background-color: #2f7cf6;
                border: none;
            }
            QPushButton#accent:hover {
                background-color: #468dff;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(5)

        top = QHBoxLayout()
        self.title_lbl = QLabel(self._t("snowman_title"))
        self.title_lbl.setStyleSheet("font-size: 13px; font-weight: 600;")
        top.addWidget(self.title_lbl)
        top.addStretch()
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(24, 22)
        close_btn.clicked.connect(self.hide)
        top.addWidget(close_btn)
        layout.addLayout(top)

        self.preview = QWidget()
        self.preview.setMinimumHeight(145)
        self.preview.paintEvent = lambda _e: paint_snowman_figure(
            QPainter(self.preview),
            self.parts,
            float(self.preview.width()) * 0.5,
            float(self.preview.height()) * 0.90,
            scale=min(1.05, self.scale_pct / 100.0) * (0.78 if self.tiers == 3 else 0.95),
            tiers=self.tiers,
        )
        layout.addWidget(self.preview)

        self.tiers_btn = QPushButton()
        self.tiers_btn.clicked.connect(self._cycle_tiers)
        layout.addWidget(self.tiers_btn)

        self.scale_lbl = QLabel()
        layout.addWidget(self.scale_lbl)
        self.scale_slider = QSlider(Qt.Orientation.Horizontal)
        self.scale_slider.setRange(70, 145)
        self.scale_slider.setValue(self.scale_pct)
        self.scale_slider.valueChanged.connect(self._on_scale_changed)
        layout.addWidget(self.scale_slider)

        self.cb_carrot = QCheckBox()
        self.cb_carrot.setChecked(self.parts["carrot"])
        self.cb_scarf = QCheckBox()
        self.cb_scarf.setChecked(self.parts["scarf"])
        self.cb_hat = QCheckBox()
        self.cb_hat.setChecked(self.parts["hat"])
        self.cb_bucket = QCheckBox()
        self.cb_bucket.setChecked(self.parts["bucket"])
        self.cb_buttons = QCheckBox()
        self.cb_buttons.setChecked(self.parts["buttons"])

        for cb, key in [
            (self.cb_carrot, "carrot"),
            (self.cb_scarf, "scarf"),
            (self.cb_hat, "hat"),
            (self.cb_bucket, "bucket"),
            (self.cb_buttons, "buttons"),
        ]:
            cb.toggled.connect(lambda checked, k=key: self._toggle_part(k, checked))
            layout.addWidget(cb)

        btn_row = QHBoxLayout()
        self.place_btn = QPushButton()
        self.place_btn.setObjectName("accent")
        self.place_btn.clicked.connect(self._place)
        btn_row.addWidget(self.place_btn)

        self.clear_btn = QPushButton()
        self.clear_btn.clicked.connect(self._remove)
        btn_row.addWidget(self.clear_btn)
        layout.addLayout(btn_row)

        outer.addWidget(card)

    def _notify_live_update(self):
        self.preview.update()
        if callable(self.on_place_snowman):
            self.on_place_snowman(self.get_config(), announce=False, keep_existing=True)

    def _cycle_tiers(self):
        self.tiers = 3 if self.tiers == 2 else 2
        self.tiers_btn.setText(self._t("snowman_tiers", tiers=self.tiers))
        self._notify_live_update()

    def _on_scale_changed(self, val: int):
        self.scale_pct = int(val)
        self.scale_lbl.setText(self._t("snowman_scale", val=self.scale_pct))
        self._notify_live_update()

    def _toggle_part(self, key: str, checked: bool):
        if key == "hat" and checked:
            self.parts["bucket"] = False
            self.cb_bucket.blockSignals(True)
            self.cb_bucket.setChecked(False)
            self.cb_bucket.blockSignals(False)
        elif key == "bucket" and checked:
            self.parts["hat"] = False
            self.cb_hat.blockSignals(True)
            self.cb_hat.setChecked(False)
            self.cb_hat.blockSignals(False)
        self.parts[key] = checked
        self._notify_live_update()

    def _place(self):
        if callable(self.on_place_snowman):
            self.on_place_snowman(self.get_config(), announce=True, keep_existing=False)

    def _remove(self):
        if callable(self.on_remove_snowman):
            self.on_remove_snowman()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = (
                event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)

    def mouseReleaseEvent(self, _event):
        self._drag_pos = None


class SnowCanvas(QWidget):
    """Оверлей: снег, бабах при сворачивании окна, буря + сани, снегоход, боке-гирлянда, подарки, снеговик и пингвин."""

    def __init__(
        self,
        screen_rect,
        on_shovel_changed=None,
        on_gift_opened=None,
        on_gift_timer_tick=None,
        on_status_message=None,
        on_plow_changed=None,
        lang: str = "ru",
    ):
        super().__init__()
        self.screen_w = screen_rect.width()
        self.screen_h = screen_rect.height()
        self.on_shovel_changed = on_shovel_changed
        self.on_gift_opened = on_gift_opened
        self.on_gift_timer_tick = on_gift_timer_tick
        self.on_status_message = on_status_message
        self.on_plow_changed = on_plow_changed
        self.lang = lang if lang in I18N else "ru"

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowDoesNotAcceptFocus
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.setMouseTracking(True)
        self.setGeometry(screen_rect)

        self.snow_enabled = True
        self.paused = False
        self.intensity = 90
        self.contrast = 0.48
        self.wind_strength = 0.20
        self.graphics_level = 1
        self.accumulate_on_windows = True
        self.show_garlands = True
        self.bokeh_mode = False
        self.shovel_mode = False

        self.ignore_hwnds: set[int] = set()
        self.surfaces: dict[int, Surface] = {}
        self.floor_y = self.screen_h - 46
        self.surfaces[0] = Surface(
            key=0,
            x1=0,
            x2=self.screen_w,
            y=self.floor_y,
            step=12,
            has_garland=False,
        )

        self.cfg = load_overlay_config()
        self.show_ny_timer = bool(self.cfg.get("show_ny_timer", True))
        self.ny_timer_expanded = bool(self.cfg.get("ny_timer_expanded", False))
        pos = self.cfg.get("ny_timer_pos", [20.0, 18.0])
        if not (isinstance(pos, (list, tuple)) and len(pos) == 2):
            pos = [20.0, 18.0]
        self._ny_pos_x = max(8.0, min(float(self.screen_w - 380), float(pos[0])))
        self._ny_pos_y = max(8.0, min(float(self.screen_h - 160), float(pos[1])))
        self._ny_dragging = False
        self._ny_drag_moved = False
        self._ny_drag_offset = (0.0, 0.0)

        self.night_tint = bool(self.cfg.get("night_tint", True))
        self.cursor_vortex = bool(self.cfg.get("cursor_vortex", True))
        self.aurora_ribbon = bool(self.cfg.get("aurora_ribbon", True))
        self.frost_sparkles = bool(self.cfg.get("frost_sparkles", True))
        self._sparkles: list[list[float]] = []

        self._sprite_bank = build_flake_sprite_bank()
        self._ny_badge_rect = QRectF(self._ny_pos_x, self._ny_pos_y, 216, 34)
        self._ny_close_rect = QRectF(self._ny_pos_x + 188, self._ny_pos_y + 6, 22, 22)

        self.flakes: list[list[float]] = []
        self._sync_flake_count()

        self.prev_mx: float | None = None
        self.prev_my: float | None = None
        self.brush_swing = 0.0
        self.sparks: list[list[float]] = []
        self.boom_waves: list[list[float]] = []

        self.sleigh_active = False
        self.sleigh_pattern = "wave"
        self.sleigh_dir = 1.0
        self.sleigh_x = -240.0
        self.sleigh_y = 95.0
        self.sleigh_base_y = 95.0
        self.sleigh_angle = 0.0
        self.sleigh_trail: list[list[float]] = []
        self.sleigh_timer_ticks = 0
        self.sleigh_interval_ticks = 60 * 25
        self.gift_timer_ticks = 0
        self.gift_interval_ticks = 60 * 300
        self.gift_dropped_this_pass = False

        self.gifts: list[list] = []

        # Мини-снегоуборщик (снегоход) по нижнему сугробу
        self.plow_active = False
        self.plow_x = -80.0
        self.plow_dir = 1.0
        self.plow_timer_ticks = 0

        self.snowman_data: dict | None = None
        self.dragging_snowman = False

        self.stale_snow_ticks = 0
        self.penguin_active = False
        self.penguin_x = 0.0
        self.penguin_y = 0.0
        self.penguin_dir = 1.0
        self.penguin_surf_key = 0
        self.penguin_stride = 0.0

        self.phase_time = 0.0
        self.tick_counter = 0
        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self._on_tick)
        self.fps_limit = int(self.cfg.get("fps_limit", 60))
        interval_ms = 33 if self.fps_limit <= 30 else 16
        self.anim_timer.start(interval_ms)

        self.win_timer = QTimer(self)
        self.win_timer.timeout.connect(self._refresh_windows)
        self.win_timer.start(180)

    def _t(self, key: str, **kwargs):
        val = I18N[self.lang][key]
        if isinstance(val, str) and kwargs:
            return val.format(**kwargs)
        return val

    def _notify_plow_changed(self):
        if callable(self.on_plow_changed):
            self.on_plow_changed(self.plow_active)

    def seconds_until_next_gift(self) -> int:
        rem_ticks = max(0, self.gift_interval_ticks - self.gift_timer_ticks)
        return rem_ticks // 60

    def _apply_clickthrough_style(self):
        hwnd = int(self.winId())
        if not hwnd or not user32.IsWindow(hwnd):
            return
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        base = style | WS_EX_LAYERED | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE
        interactive = (
            self.shovel_mode
            or bool(self.gifts)
            or (self.snowman_data is not None)
            or self.dragging_snowman
            or self.show_ny_timer
        )
        new_style = (base & ~WS_EX_TRANSPARENT) if interactive else (base | WS_EX_TRANSPARENT)
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, new_style)
        user32.SetWindowPos(
            hwnd,
            0,
            0,
            0,
            0,
            0,
            SWP_NOSIZE | SWP_NOMOVE | SWP_NOZORDER | SWP_FRAMECHANGED,
        )

    def showEvent(self, event):
        super().showEvent(event)
        hwnd = int(self.winId())
        self.ignore_hwnds.add(hwnd)
        self._apply_clickthrough_style()

    def _snowman_screen_pos(self) -> tuple[float, float] | None:
        if self.snowman_data is None:
            return None
        surf = self.surfaces.get(self.snowman_data["surf_key"], self.surfaces[0])
        sx = float(self.snowman_data["x"])
        sy = float(surf.y) - surf.height_at(sx)
        return (sx, sy)

    def set_snowman(self, cfg: dict, announce: bool = True, keep_existing: bool = False):
        parts = dict(cfg.get("parts", {}))
        tiers = 3 if int(cfg.get("tiers", 2)) >= 3 else 2
        scale = max(0.55, min(1.55, float(cfg.get("scale", 0.85))))

        if keep_existing and self.snowman_data is not None:
            self.snowman_data["parts"] = parts
            self.snowman_data["tiers"] = tiers
            self.snowman_data["scale"] = scale
            self._apply_clickthrough_style()
            self.update()
            return

        surf = self.surfaces.get(0)
        sx = self.screen_w * 0.72
        if len(self.surfaces) > 1:
            win_surf = next(
                (s for k, s in self.surfaces.items() if k != 0 and (s.x2 - s.x1) > 260),
                None,
            )
            if win_surf is not None:
                surf = win_surf
                sx = (win_surf.x1 + win_surf.x2) * 0.5
        surf_key = surf.key if surf else 0
        if surf:
            margin = max(26.0, 34.0 * scale)
            sx = max(surf.x1 + margin, min(surf.x2 - margin, sx))
        self.snowman_data = {
            "parts": parts,
            "tiers": tiers,
            "scale": scale,
            "x": sx,
            "surf_key": surf_key,
        }
        self._apply_clickthrough_style()
        self.update()
        if announce and callable(self.on_status_message):
            self.on_status_message(self._t("snowman_placed_msg"))

    def remove_snowman(self):
        self.snowman_data = None
        self.dragging_snowman = False
        self._apply_clickthrough_style()
        self.update()
        if callable(self.on_status_message):
            self.on_status_message(self._t("snowman_removed_msg"))

    def stop_plow_now(self):
        if self.plow_active:
            self.plow_active = False
            self.plow_timer_ticks = 0
            self._notify_plow_changed()
            self.update()
            if callable(self.on_status_message):
                self.on_status_message(self._t("plow_stopped_msg"))

    def toggle_plow_now(self):
        if self.plow_active:
            self.stop_plow_now()
        else:
            self.launch_plow_now()

    def launch_plow_now(self):
        if not self.snow_enabled:
            self.set_snow_enabled(True)
        self.paused = False
        self.plow_active = True
        self.plow_dir = 1.0
        self.plow_x = -60.0
        self._notify_plow_changed()
        if callable(self.on_status_message):
            self.on_status_message(self._t("plow_msg"))

    def trigger_snow_boom(
        self,
        cx: float,
        cy: float,
        power: float = 1.0,
        status_key: str | None = None,
    ):
        p_clamped = max(0.65, min(2.0, power))
        burst_flakes = int(
            (68 if self.graphics_level == 2 else 48 if self.graphics_level == 1 else 30)
            * p_clamped
        )
        for _ in range(burst_flakes):
            layer = random.choices((0, 1, 2), weights=(0.35, 0.42, 0.23))[0]
            layer_scale = (0.58, 0.96, 1.45)[layer]
            spread_x = random.gauss(0.0, 34.0 * p_clamped)
            spread_y = random.gauss(0.0, 22.0 * p_clamped)
            vx_init = spread_x * 0.055 + self.wind_strength * 2.4
            vy_init = random.uniform(0.9, 2.4) * (0.65 + 0.32 * layer)
            r = random.uniform(1.3, 3.5) * layer_scale
            phase = random.uniform(0.0, math.tau)
            alpha_mul = (0.55, 0.85, 1.0)[layer] * random.uniform(0.82, 1.05)
            kind = random.choices((0, 1, 2), weights=(0.32, 0.38, 0.30))[0]
            spin = random.uniform(-0.045, 0.045)
            self.flakes.append(
                [
                    cx + spread_x,
                    cy + spread_y,
                    r,
                    vy_init,
                    vx_init,
                    phase,
                    alpha_mul,
                    float(layer),
                    float(kind),
                    spin,
                ]
            )
            if self.frost_sparkles and random.random() < 0.35:
                self._sparkles.append(
                    [
                        cx + spread_x * 1.15,
                        cy + spread_y * 1.15,
                        random.uniform(0.0, math.tau),
                        random.uniform(0.08, 0.18),
                        random.uniform(2.5, 5.5),
                    ]
                )

        for surf in self.surfaces.values():
            if surf.x1 - 45 <= cx <= surf.x2 + 45 and abs(surf.y - cy) <= 160:
                for offset in (-24, -12, 0, 12, 24):
                    wx = cx + offset
                    if surf.x1 <= wx <= surf.x2:
                        surf.deposit(wx, amount=0.75 * p_clamped, max_height=16.0)

        self.update()
        if status_key and callable(self.on_status_message):
            self.on_status_message(self._t(status_key))

    def trigger_start_winter_boom(self):
        if not self.snow_enabled:
            self.set_snow_enabled(True)
        self.paused = False
        self.trigger_snow_boom(
            self.screen_w * 0.5,
            self.screen_h * 0.42,
            power=1.45,
            status_key="start_boom_msg",
        )

    def _dissolve_surface_into_snow(self, surf: Surface, with_boom: bool = True):
        peak_h = max(surf.bins) if surf.bins else 0.0
        mid_x = (surf.x1 + surf.x2) * 0.5
        if with_boom and surf.key != 0 and peak_h > 1.0:
            self.trigger_snow_boom(
                mid_x,
                surf.y - peak_h * 0.5,
                power=min(1.65, 0.85 + peak_h / 9.5),
                status_key="boom_msg",
            )
        spawned = 0
        for i, h in enumerate(surf.bins):
            if h > 1.2 and spawned < 24:
                wx = surf.x1 + i * surf.step + random.uniform(-4, 4)
                wy = surf.y - h - random.uniform(0, 4)
                layer = random.choices((0, 1, 2), weights=(0.35, 0.45, 0.20))[0]
                kind = random.choices((0, 1, 2), weights=(0.35, 0.35, 0.30))[0]
                self.flakes.append(
                    [
                        wx,
                        wy,
                        random.uniform(1.4, 3.1),
                        random.uniform(0.85, 1.95),
                        random.uniform(-1.3, 1.3),
                        random.uniform(0, math.tau),
                        random.uniform(0.65, 1.0),
                        float(layer),
                        float(kind),
                        random.uniform(-0.04, 0.04),
                    ]
                )
                spawned += 1

    def _plan_next_sleigh(self, drop_gift_now: bool = False):
        patterns = ["wave", "swoop", "glide_down", "reverse_wave"]
        self.sleigh_pattern = random.choice(patterns)
        self.sleigh_trail.clear()
        self.sleigh_active = True
        self.gift_dropped_this_pass = not drop_gift_now

        max_y = max(140.0, self.screen_h * 0.34)
        if self.sleigh_pattern == "reverse_wave":
            self.sleigh_dir = -1.0
            self.sleigh_x = float(self.screen_w + 220)
            self.sleigh_base_y = random.uniform(70.0, min(170.0, max_y))
        elif self.sleigh_pattern == "swoop":
            self.sleigh_dir = 1.0
            self.sleigh_x = -220.0
            self.sleigh_base_y = random.uniform(65.0, min(145.0, max_y))
        elif self.sleigh_pattern == "glide_down":
            self.sleigh_dir = 1.0
            self.sleigh_x = -220.0
            self.sleigh_base_y = random.uniform(55.0, 115.0)
        else:
            self.sleigh_dir = 1.0
            self.sleigh_x = -220.0
            self.sleigh_base_y = random.uniform(70.0, min(180.0, max_y))

        self.sleigh_y = self.sleigh_base_y
        self.sleigh_angle = 0.0

    def _update_sleigh_and_gifts(self):
        if not self.sleigh_active:
            self.sleigh_timer_ticks += 1
            if self.sleigh_timer_ticks >= self.sleigh_interval_ticks:
                self.sleigh_timer_ticks = 0
                should_drop = self.gift_timer_ticks >= self.gift_interval_ticks
                if should_drop:
                    self.gift_timer_ticks = 0
                self._plan_next_sleigh(drop_gift_now=should_drop)
        else:
            prev_x = self.sleigh_x
            prev_y = self.sleigh_y
            base_speed = 4.9 if self.sleigh_pattern == "swoop" else 4.3

            gust_resistance = self.wind_strength * (0.42 if self.wind_strength > 0.72 else 0.18)
            effective_speed = max(1.65, base_speed * (1.0 - gust_resistance))
            self.sleigh_x += effective_speed * self.sleigh_dir

            norm_x = max(
                0.0, min(1.0, (self.sleigh_x + 220.0) / max(1.0, self.screen_w + 440.0))
            )
            turbulence = math.sin(self.phase_time * 3.1) * (self.wind_strength * 5.2)

            if self.sleigh_pattern == "wave":
                target_y = (
                    self.sleigh_base_y
                    + math.sin(norm_x * math.tau * 1.4) * 24.0
                    + turbulence
                )
            elif self.sleigh_pattern == "reverse_wave":
                target_y = (
                    self.sleigh_base_y
                    + math.sin((1.0 - norm_x) * math.tau * 1.2) * 22.0
                    + turbulence
                )
            elif self.sleigh_pattern == "swoop":
                arc = math.sin(norm_x * math.pi)
                target_y = (
                    self.sleigh_base_y
                    + arc * min(120.0, self.screen_h * 0.16)
                    + turbulence
                )
            else:
                target_y = (
                    self.sleigh_base_y
                    + norm_x * min(110.0, self.screen_h * 0.14)
                    + math.sin(norm_x * math.pi * 3.0) * 9.0
                    + turbulence
                )

            self.sleigh_y += (target_y - self.sleigh_y) * 0.18

            if not self.gift_dropped_this_pass and 0.35 <= norm_x <= 0.65:
                self.gift_dropped_this_pass = True
                orn_meta = random.choice(ORNAMENT_PALETTE)
                self.gifts.append(
                    [
                        self.sleigh_x,
                        self.sleigh_y + 12.0,
                        2.0,
                        random.uniform(0, math.tau),
                        False,
                        0,
                        orn_meta[0],
                        orn_meta[1],
                        orn_meta[2],
                    ]
                )
                self._apply_clickthrough_style()

            dx = self.sleigh_x - prev_x
            dy = self.sleigh_y - prev_y
            raw_angle = math.degrees(
                math.atan2(dy, abs(dx) if abs(dx) > 0.2 else 1.0)
            ) * 0.5
            clamped_angle = max(-18.0, min(18.0, raw_angle))
            self.sleigh_angle += (clamped_angle - self.sleigh_angle) * 0.22

            tail_x = self.sleigh_x - 24.0 * self.sleigh_dir
            if random.random() < 0.7:
                self.sleigh_trail.append(
                    [
                        tail_x + random.uniform(-12.0, 6.0),
                        self.sleigh_y + random.uniform(-6.0, 10.0),
                        random.uniform(1.8, 3.2),
                        1.0,
                    ]
                )

            alive_trail = []
            for tr in self.sleigh_trail:
                tr[0] -= 0.7 * self.sleigh_dir + self.wind_strength * 1.6
                tr[1] += 0.45
                tr[3] -= 0.028
                if tr[3] > 0.05:
                    alive_trail.append(tr)
            self.sleigh_trail = alive_trail

            out_left = self.sleigh_dir < 0 and self.sleigh_x < -280.0
            out_right = self.sleigh_dir > 0 and self.sleigh_x > self.screen_w + 280.0
            if out_left or out_right:
                self.sleigh_active = False
                self.sleigh_trail.clear()

        for g in self.gifts:
            if g[4]:
                surf = self.surfaces.get(g[5], self.surfaces[0])
                g[1] = surf.y - surf.height_at(g[0]) - 8.0
                continue

            g[3] += 0.055
            g[0] += math.sin(g[3]) * 0.85 + self.wind_strength * 1.5
            g[1] += g[2]
            g[2] = min(3.8, g[2] + 0.035)

            landed_surf = None
            for key, surf in self.surfaces.items():
                if surf.x1 <= g[0] <= surf.x2:
                    snow_top = surf.y - surf.height_at(g[0])
                    if g[1] + 8.0 >= snow_top and (
                        key != 0 or g[1] + 8.0 >= self.floor_y - 16.0
                    ):
                        landed_surf = surf
                        break

            if landed_surf is not None:
                g[4] = True
                g[5] = landed_surf.key
                g[1] = landed_surf.y - landed_surf.height_at(g[0]) - 8.0
                self._spawn_sparks(g[0], g[1] + 4.0, 0.0, 10)

    def _update_plow(self):
        if not self.plow_active:
            self.plow_timer_ticks += 1
            if self.plow_timer_ticks >= 60 * 55 and self.surfaces[0].total_snow() > 320.0:
                self.plow_timer_ticks = 0
                self.launch_plow_now()
            return

        self.plow_x += 3.2 * self.plow_dir
        floor = self.surfaces[0]
        cleared = floor.brush_range(self.plow_x - 28.0, self.plow_x + 28.0)
        if cleared > 0.4 and random.random() < 0.7:
            self._spawn_sparks(self.plow_x + 22.0 * self.plow_dir, floor.y - 6.0, self.plow_dir, 4)
        if self.plow_x > self.screen_w + 90.0:
            self.plow_active = False
            self._notify_plow_changed()

    def _update_penguin_cleaner(self):
        if self.penguin_active:
            surf = self.surfaces.get(self.penguin_surf_key, self.surfaces[0])
            self.penguin_x += self.penguin_dir * 2.5
            self.penguin_stride += 0.24
            surf.brush_range(self.penguin_x - 24.0, self.penguin_x + 24.0)
            self.penguin_y = surf.y - surf.height_at(self.penguin_x)
            if random.random() < 0.4:
                self._spawn_sparks(
                    self.penguin_x, self.penguin_y - 4.0, self.penguin_dir, 2
                )

            reached_end = (self.penguin_dir > 0 and self.penguin_x >= surf.x2 - 20) or (
                self.penguin_dir < 0 and self.penguin_x <= surf.x1 + 20
            )
            if reached_end or surf.total_snow() < 15.0:
                self.penguin_active = False
                self.stale_snow_ticks = 0
            return

        heavy_snow_threshold = max(260.0, len(self.surfaces) * 145.0)
        total_snow = sum(s.total_snow() for s in self.surfaces.values())
        if total_snow > heavy_snow_threshold:
            self.stale_snow_ticks += 1
            if self.stale_snow_ticks >= 60 * 95:
                self.stale_snow_ticks = 0
                target_surf = max(self.surfaces.values(), key=lambda s: s.total_snow())
                self.penguin_active = True
                self.penguin_surf_key = target_surf.key
                self.penguin_dir = 1.0
                self.penguin_x = float(target_surf.x1 + 24)
                self.penguin_y = float(target_surf.y)
                if callable(self.on_status_message):
                    self.on_status_message(self._t("penguin_clean_msg"))
                if callable(self.on_gift_opened):
                    self.on_gift_opened(1, bonus_pts=2)
        else:
            self.stale_snow_ticks = max(0, self.stale_snow_ticks - 1)

    def launch_sleigh_now(self):
        if not self.snow_enabled:
            self.set_snow_enabled(True)
        self.paused = False
        self.sleigh_timer_ticks = 0
        self._plan_next_sleigh(drop_gift_now=False)

    def set_shovel_mode(self, enabled: bool):
        new_mode = bool(enabled)
        if self.shovel_mode == new_mode:
            self._apply_clickthrough_style()
            return
        self.shovel_mode = new_mode
        self.prev_mx = None
        self.prev_my = None
        self.brush_swing = 0.0
        self._apply_clickthrough_style()
        self.update()
        if callable(self.on_shovel_changed):
            self.on_shovel_changed(self.shovel_mode)

    def set_snow_enabled(self, enabled: bool):
        self.snow_enabled = enabled
        if not enabled:
            self.set_shovel_mode(False)
            self.dragging_snowman = False
            self.sleigh_active = False
            self.plow_active = False
            self._notify_plow_changed()
            self.penguin_active = False
            self.sleigh_trail.clear()
            self.flakes.clear()
            self.sparks.clear()
            self.boom_waves.clear()
            for surf in self.surfaces.values():
                surf.bins = [0.0] * len(surf.bins)
        else:
            self.paused = False
            self._sync_flake_count()
            self._refresh_windows()
        self.update()

    def _spawn_flake(self, random_y: bool = False) -> list[float]:
        layer = random.choices((0, 1, 2), weights=(0.45, 0.37, 0.18))[0]
        layer_scale = (0.58, 0.96, 1.45)[layer]
        max_r = (3.6 if self.graphics_level == 2 else 3.2 if self.graphics_level == 1 else 2.7) * layer_scale
        r = random.uniform(1.1 * layer_scale, max_r)
        x = random.uniform(-60, self.screen_w + 60)
        y = random.uniform(0, self.screen_h) if random_y else random.uniform(-55, -5)
        vy = random.uniform(0.75, 2.05) * (0.62 + 0.35 * layer) * (1.0 + self.wind_strength * 0.42)
        phase = random.uniform(0, math.tau)
        alpha_mul = (0.48, 0.78, 0.98)[layer] * random.uniform(0.78, 1.05)
        kind = 0 if layer == 2 and random.random() < 0.65 else random.choices((0, 1, 2), weights=(0.35, 0.35, 0.30))[0]
        spin = random.uniform(-0.045, 0.045)
        return [x, y, r, vy, 0.0, phase, alpha_mul, float(layer), float(kind), spin]

    def _sync_flake_count(self):
        if not self.snow_enabled:
            self.flakes.clear()
            return
        level_mul = (
            1.25
            if self.graphics_level == 2
            else 1.05
            if self.graphics_level == 1
            else 0.88
        )
        storm_bonus = int(self.wind_strength * 70)
        target = max(20, min(260, int(self.intensity * level_mul) + storm_bonus))
        while len(self.flakes) < target:
            self.flakes.append(self._spawn_flake(random_y=True))
        if len(self.flakes) > target:
            del self.flakes[target:]

    def _refresh_windows(self):
        if not self.snow_enabled or self.paused:
            return
        if not self.accumulate_on_windows:
            for key in list(self.surfaces.keys()):
                if key != 0:
                    self._dissolve_surface_into_snow(
                        self.surfaces.pop(key), with_boom=True
                    )
            return

        active = get_active_window_top(self.ignore_hwnds, self.screen_w, self.screen_h)
        alive_keys = {0}

        if active is not None:
            hwnd, x1, x2, top_y = active
            alive_keys.add(hwnd)
            if hwnd in self.surfaces:
                self.surfaces[hwnd].update_bounds(x1, x2, top_y)
            else:
                self.surfaces[hwnd] = Surface(
                    key=hwnd,
                    x1=x1,
                    x2=x2,
                    y=top_y,
                    step=10,
                    has_garland=True,
                )

        for key in list(self.surfaces.keys()):
            if key not in alive_keys:
                self._dissolve_surface_into_snow(
                    self.surfaces.pop(key), with_boom=True
                )

        if self.snowman_data and self.snowman_data["surf_key"] not in self.surfaces:
            self.snowman_data["surf_key"] = 0

    def clear_all_snow(self):
        for surf in self.surfaces.values():
            surf.bins = [0.0] * len(surf.bins)
        self.sparks.clear()
        self.boom_waves.clear()
        self.stale_snow_ticks = 0
        self.update()

    def _spawn_sparks(self, x: float, y: float, dir_x: float, count: int):
        cap = 26 if self.graphics_level == 2 else 16 if self.graphics_level == 1 else 10
        for _ in range(min(cap, count)):
            vx = (1.5 if dir_x >= 0 else -1.5) * random.uniform(
                1.0, 3.8
            ) + self.wind_strength * 2.5
            self.sparks.append(
                [
                    x + random.uniform(-6, 6),
                    y - random.uniform(1, 7),
                    vx,
                    random.uniform(-4.5, -1.4),
                    random.uniform(1.6, 3.4 if self.graphics_level == 2 else 2.6),
                    1.0,
                ]
            )

    def _try_collect_gift_at(self, mx: float, my: float) -> bool:
        for idx, g in enumerate(self.gifts):
            if abs(mx - g[0]) <= 24.0 and abs(my - g[1]) <= 24.0:
                gift = self.gifts.pop(idx)
                self._apply_clickthrough_style()
                self._spawn_sparks(gift[0], gift[1], 0.0, 18)
                orn_name = gift[6] if len(gift) > 6 else None
                if callable(self.on_gift_opened):
                    self.on_gift_opened(1, bonus_pts=3, specific_orn=orn_name)
                return True
        return False

    def _hit_snowman_at(self, mx: float, my: float) -> bool:
        pos = self._snowman_screen_pos()
        if pos is None or self.snowman_data is None:
            return False
        sx, sy = pos
        scale = float(self.snowman_data.get("scale", 0.85))
        height_h = (92.0 if int(self.snowman_data.get("tiers", 2)) >= 3 else 72.0) * scale
        return abs(mx - sx) <= 34.0 * scale and (sy - height_h) <= my <= (sy + 12.0 * scale)

    def _attach_snowman_to_cursor(self, mx: float, my: float):
        if self.snowman_data is None:
            return
        best_surf = self.surfaces[0]
        best_dist = abs(my - best_surf.y)
        for surf in self.surfaces.values():
            if surf.x1 - 15.0 <= mx <= surf.x2 + 15.0:
                d = abs(my - surf.y)
                if d < best_dist:
                    best_dist = d
                    best_surf = surf
        scale = float(self.snowman_data.get("scale", 0.85))
        margin = max(24.0, 32.0 * scale)
        clamped_x = max(float(best_surf.x1) + margin, min(float(best_surf.x2) - margin, mx))
        self.snowman_data["surf_key"] = best_surf.key
        self.snowman_data["x"] = clamped_x

    def _brush_at(self, mx: float, my: float, dx: float):
        self._try_collect_gift_at(mx, my)
        radius_x = 34.0
        for surf in self.surfaces.values():
            if surf.x1 - 20 <= mx <= surf.x2 + 20 and abs(my - surf.y) <= 26.0:
                cleared = surf.brush_range(mx - radius_x, mx + radius_x)
                if cleared > 0.35:
                    self.stale_snow_ticks = max(0, self.stale_snow_ticks - 45)
                    self._spawn_sparks(mx, surf.y, dx, int(cleared * 1.4))

    def mouseMoveEvent(self, event):
        if not self.snow_enabled:
            return
        pos = event.position()
        mx, my = float(pos.x()), float(pos.y())

        if self._ny_dragging:
            dx = mx - self._ny_drag_offset[0]
            dy = my - self._ny_drag_offset[1]
            if math.hypot(dx, dy) > 4.0:
                self._ny_drag_moved = True
            w_box = self._ny_badge_rect.width()
            h_box = self._ny_badge_rect.height()
            self._ny_pos_x = max(8.0, min(float(self.screen_w) - w_box - 8.0, mx - self._ny_drag_offset[0]))
            self._ny_pos_y = max(8.0, min(float(self.screen_h) - h_box - 8.0, my - self._ny_drag_offset[1]))
            self._sync_ny_rects()
            self.update()
            return

        if self.dragging_snowman and self.snowman_data is not None:
            self._attach_snowman_to_cursor(mx, my)
            self.update()
            return

        if not self.shovel_mode:
            return

        dx = 0.0 if self.prev_mx is None else mx - self.prev_mx
        if abs(dx) > 0.5:
            self.brush_swing = max(-1.0, min(1.0, dx / 12.0))
        self.prev_mx = mx
        self.prev_my = my
        self._brush_at(mx, my, dx)
        self.update()

    def mousePressEvent(self, event):
        if not self.snow_enabled:
            return
        pos = event.position()
        mx, my = float(pos.x()), float(pos.y())

        if event.button() == Qt.MouseButton.LeftButton:
            if self.show_ny_timer and self._ny_close_rect.contains(QPointF(mx, my)):
                self.set_ny_timer_visible(False)
                self.update()
                return
            if self.show_ny_timer and self._ny_badge_rect.contains(QPointF(mx, my)):
                self._ny_dragging = True
                self._ny_drag_moved = False
                self._ny_drag_offset = (mx - self._ny_pos_x, my - self._ny_pos_y)
                self.update()
                return
            if self._try_collect_gift_at(mx, my):
                self.update()
                return
            if self._hit_snowman_at(mx, my):
                self.dragging_snowman = True
                self._apply_clickthrough_style()
                self._attach_snowman_to_cursor(mx, my)
                self.update()
                return

        if not self.shovel_mode:
            return
        if event.button() == Qt.MouseButton.RightButton:
            self.set_shovel_mode(False)
            return
        self.prev_mx = mx
        self.prev_my = my
        self._brush_at(mx, my, 1.0)
        self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self._ny_dragging:
            self._ny_dragging = False
            if not self._ny_drag_moved:
                self.ny_timer_expanded = not self.ny_timer_expanded
                self.cfg["ny_timer_expanded"] = self.ny_timer_expanded
            self.cfg["ny_timer_pos"] = [self._ny_pos_x, self._ny_pos_y]
            save_overlay_config(self.cfg)
            self._sync_ny_rects()
            self.update()
            return
        if event.button() == Qt.MouseButton.LeftButton and self.dragging_snowman:
            self.dragging_snowman = False
            self._apply_clickthrough_style()
            self.update()

    def _on_tick(self):
        if not self.snow_enabled or self.paused:
            return

        try:
            self.tick_counter += 1
            self.phase_time += 0.045 + self.wind_strength * 0.05
            self.gift_timer_ticks += 1
            if self.gift_timer_ticks % 60 == 0 and callable(self.on_gift_timer_tick):
                self.on_gift_timer_tick(self.seconds_until_next_gift())

            self.brush_swing *= 0.86
            self._update_sleigh_and_gifts()
            self._update_plow()
            self._update_penguin_cleaner()

            alive_waves = []
            for bw in self.boom_waves:
                bw[2] += 6.0 + self.wind_strength * 3.0
                bw[4] -= 0.035
                if bw[2] < bw[3] and bw[4] > 0.03:
                    alive_waves.append(bw)
            self.boom_waves = alive_waves

            cursor = QCursor.pos()
            mx, my = float(cursor.x()), float(cursor.y())

            alive_sparks = []
            for sp in self.sparks:
                sp[0] += sp[2] + self.wind_strength * 2.2
                sp[1] += sp[3]
                sp[3] += 0.25
                sp[5] -= 0.032
                if sp[5] > 0.05 and sp[1] < self.screen_h + 15:
                    alive_sparks.append(sp)
            self.sparks = alive_sparks

            active_surfs = list(self.surfaces.values())
            wind_gust = (
                self.wind_strength * (6.0 + 2.4 * math.sin(self.phase_time * 1.9))
            )

            for f in self.flakes:
                layer = int(f[7]) if len(f) > 7 else 1
                spin = f[9] if len(f) > 9 else 0.0
                f[5] += (0.022 + self.wind_strength * 0.04) + spin
                parallax = (0.55, 0.95, 1.38)[layer]
                sway = math.sin(f[5]) * (0.42 + self.wind_strength * 1.75) * parallax + wind_gust * (
                    0.45 + parallax * 0.35
                )

                dx = f[0] - mx
                dy = f[1] - my
                dist_sq = dx * dx + dy * dy
                if self.cursor_vortex and 1.0 < dist_sq < 11000.0:
                    dist = math.sqrt(dist_sq)
                    push = (105.0 - dist) * 0.024 * parallax
                    tx, ty = -dy / dist, dx / dist
                    f[4] += ((dx / dist) * push + tx * push * 0.35)

                f[4] *= 0.91
                old_y = f[1]
                f[0] += sway + f[4]
                f[1] += f[3] * (1.0 + self.wind_strength * 0.35)

                if f[0] < -40:
                    f[0] = self.screen_w + 35
                elif f[0] > self.screen_w + 40:
                    f[0] = -35

                landed = False
                for surf in active_surfs:
                    if surf.x1 <= f[0] <= surf.x2:
                        if old_y <= surf.y + 2 and f[1] >= surf.y - 1:
                            max_h = 13.0 if surf.key != 0 else 17.0
                            surf.deposit(f[0], amount=0.88, max_height=max_h)
                            landed = True
                            break

                if landed or f[1] > self.screen_h + 10:
                    f[:] = self._spawn_flake(random_y=False)

            if self.frost_sparkles:
                if random.random() < 0.28 and len(self._sparkles) < 36:
                    self._sparkles.append(
                        [
                            random.uniform(20, self.screen_w - 20),
                            random.uniform(20, self.screen_h - 65),
                            random.uniform(0.0, math.tau),
                            random.uniform(0.04, 0.11),
                            random.uniform(2.5, 6.0),
                        ]
                    )
                alive_sp = []
                for sp in self._sparkles:
                    sp[2] += sp[3]
                    if sp[2] < math.pi:
                        alive_sp.append(sp)
                self._sparkles = alive_sp
            else:
                self._sparkles.clear()

            if self.tick_counter % 15 == 0:
                self._sync_flake_count()
            self.update()
        except Exception:
            pass

    def _draw_snow_cap(self, painter: QPainter, surf: Surface):
        if max(surf.bins) < 0.7:
            return

        pts: list[tuple[float, float]] = []
        wave_amp = 1.0 if self.graphics_level >= 1 else 0.25
        for i, h in enumerate(surf.bins):
            px = min(float(surf.x2), float(surf.x1 + i * surf.step))
            wave = max(0.0, math.sin(i * 0.45 + self.phase_time * 0.25) * wave_amp)
            py = float(surf.y) - float(h) - wave
            pts.append((px, py))

        if len(pts) < 2:
            return

        base_y = float(surf.y) + 1.5
        body_path = QPainterPath()
        body_path.moveTo(pts[0][0], base_y)
        body_path.lineTo(pts[0][0], pts[0][1])

        for i in range(1, len(pts)):
            x0, y0 = pts[i - 1]
            x1, y1 = pts[i]
            body_path.quadTo(x0, y0, (x0 + x1) * 0.5, (y0 + y1) * 0.5)

        body_path.lineTo(pts[-1][0], pts[-1][1])
        body_path.lineTo(pts[-1][0], base_y)
        body_path.closeSubpath()

        alpha_top = int(90 + 165 * self.contrast)
        alpha_bot = int(50 + 115 * self.contrast)
        min_top_y = min(p[1] for p in pts)

        snow_grad = QLinearGradient(0.0, min_top_y, 0.0, base_y)
        snow_grad.setColorAt(0.0, QColor(250, 253, 255, alpha_top))
        snow_grad.setColorAt(0.7, QColor(220, 236, 252, alpha_bot))
        snow_grad.setColorAt(1.0, QColor(186, 212, 238, max(25, alpha_bot - 10)))

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(snow_grad)
        painter.drawPath(body_path)

        crest_path = QPainterPath()
        crest_path.moveTo(pts[0][0], pts[0][1] + 0.6)
        for i in range(1, len(pts)):
            x0, y0 = pts[i - 1]
            x1, y1 = pts[i]
            crest_path.quadTo(x0, y0 + 0.6, (x0 + x1) * 0.5, (y0 + y1) * 0.5 + 0.6)
        painter.setPen(QPen(QColor(255, 255, 255, min(255, alpha_top + 25)), 1.4))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(crest_path)

    def _draw_garland(self, painter: QPainter, surf: Surface):
        if not self.show_garlands or not surf.has_garland:
            return
        span = surf.x2 - surf.x1
        if span < 260:
            return

        step = 38
        start_x = surf.x1 + 20
        right_margin = 148 if surf.key != 0 else 20
        end_x = surf.x2 - right_margin
        if end_x - start_x < 120:
            return

        points: list[tuple[float, float, int]] = []
        idx = 0
        x = start_x
        while x <= end_x:
            sag = 7.5 if idx % 2 == 0 else 11.5
            by = surf.y + 2.0 + sag
            points.append((float(x), by, idx))
            idx += 1
            x += step

        if not points:
            return

        cable = QPainterPath()
        anchor_y = surf.y + 2.0
        cable.moveTo(float(surf.x1 + 8), anchor_y)
        prev_x, prev_y = float(surf.x1 + 8), anchor_y
        for px, py, _ in points:
            ctrl_x = (prev_x + px) * 0.5
            ctrl_y = max(prev_y, py) + 2.5
            cable.quadTo(ctrl_x, ctrl_y, px, py - 5.0)
            prev_x, prev_y = px, py - 5.0
        cable.lineTo(float(surf.x2 - 8), anchor_y)

        painter.setPen(QPen(QColor(34, 38, 44, 215), 1.8))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(cable)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(60, 66, 74, 210))
        for px, _, _ in points[::2]:
            painter.drawRoundedRect(QRectF(px - 2.5, surf.y, 5.0, 4.0), 1.0, 1.0)

        palette = BOKEH_COLORS if self.bokeh_mode else BULB_COLORS
        for px, py, i in points:
            base = palette[i % len(palette)]
            pulse = 0.65 + 0.35 * math.sin(self.phase_time * 1.45 - i * 0.7)

            if self.bokeh_mode:
                glow_radius = 25.0 if self.graphics_level == 2 else 21.0
                glow_alpha = int(155 * pulse)
            else:
                glow_radius = (
                    17.0
                    if self.graphics_level == 2
                    else 14.0
                    if self.graphics_level == 1
                    else 11.0
                )
                glow_alpha = int((135 if self.graphics_level == 2 else 105) * pulse)

            grad = QRadialGradient(QPointF(px, py), glow_radius)
            c_glow = QColor(base)
            c_glow.setAlpha(glow_alpha)
            c_edge = QColor(base)
            c_edge.setAlpha(0)
            grad.setColorAt(0.0, c_glow)
            grad.setColorAt(1.0, c_edge)
            painter.setBrush(grad)
            painter.drawEllipse(QPointF(px, py), glow_radius, glow_radius)

            painter.setBrush(QColor(42, 46, 52, 235))
            painter.drawRoundedRect(QRectF(px - 2.6, py - 5.5, 5.2, 3.2), 1.0, 1.0)

            bulb_col = QColor(base)
            bulb_col.setAlpha(int(120 + 135 * pulse))
            painter.setBrush(bulb_col)
            painter.drawEllipse(QPointF(px, py), 4.2, 5.2)

            painter.setBrush(QColor(255, 255, 255, int(130 + 110 * pulse)))
            painter.drawEllipse(QPointF(px - 1.4, py - 1.5), 1.3, 1.8)

    def _draw_one_reindeer(
        self, painter: QPainter, rx: float, ry: float, stride: float, is_lead: bool
    ):
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#7c4d2b"))
        painter.drawRoundedRect(QRectF(rx - 10, ry - 5, 20, 10), 4.5, 4.5)
        neck = QPainterPath()
        neck.moveTo(rx + 6, ry - 3)
        neck.lineTo(rx + 12, ry - 12)
        neck.lineTo(rx + 17, ry - 10)
        neck.lineTo(rx + 11, ry + 2)
        neck.closeSubpath()
        painter.drawPath(neck)

        painter.setBrush(QColor("#8d5b36"))
        painter.drawRoundedRect(QRectF(rx + 11, ry - 15, 11, 8), 3.5, 3.5)

        limb_pen = QPen(
            QColor("#5b351b"), 2.3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap
        )
        painter.setPen(limb_pen)
        painter.drawLine(QPointF(rx - 7, ry + 4), QPointF(rx - 9 + stride, ry + 13))
        painter.drawLine(QPointF(rx - 3, ry + 4), QPointF(rx - 2 - stride, ry + 13))
        painter.drawLine(QPointF(rx + 5, ry + 4), QPointF(rx + 4 - stride, ry + 13))
        painter.drawLine(QPointF(rx + 8, ry + 4), QPointF(rx + 10 + stride, ry + 13))

        antler_pen = QPen(
            QColor("#e6d8cc"), 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap
        )
        painter.setPen(antler_pen)
        painter.drawLine(QPointF(rx + 15, ry - 15), QPointF(rx + 14, ry - 23))
        painter.drawLine(QPointF(rx + 14.5, ry - 19), QPointF(rx + 10, ry - 22))
        painter.drawLine(QPointF(rx + 14.5, ry - 21), QPointF(rx + 18, ry - 24))

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#1a1a1c"))
        painter.drawEllipse(QPointF(rx + 18, ry - 12), 1.3, 1.3)

        if is_lead:
            glow = QRadialGradient(QPointF(rx + 23, ry - 10), 8.5)
            glow.setColorAt(0.0, QColor(255, 69, 58, 175))
            glow.setColorAt(1.0, QColor(255, 69, 58, 0))
            painter.setBrush(glow)
            painter.drawEllipse(QPointF(rx + 23, ry - 10), 8.5, 8.5)
            painter.setBrush(QColor("#ff3b30"))
            painter.drawEllipse(QPointF(rx + 22.5, ry - 10), 2.5, 2.5)

    def _draw_sleigh_and_gifts(self, painter: QPainter):
        for g in self.gifts:
            gx, gy = float(g[0]), float(g[1])
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(0, 0, 0, 85))
            painter.drawEllipse(QPointF(gx, gy + 8.5), 11.0, 2.5)

            painter.setPen(QPen(QColor("#ffd60a"), 1.3))
            painter.setBrush(QColor("#d32f2f"))
            painter.drawRoundedRect(QRectF(gx - 9, gy - 9, 18, 18), 3.0, 3.0)
            painter.setPen(QPen(QColor("#ffd60a"), 2.1))
            painter.drawLine(QPointF(gx, gy - 9), QPointF(gx, gy + 9))
            painter.drawLine(QPointF(gx - 9, gy), QPointF(gx + 9, gy))
            if len(g) > 8 and g[8]:
                orn_col = QColor(g[8])
                painter.setPen(QPen(QColor(15, 23, 42, 210), 1.0))
                painter.setBrush(orn_col)
                painter.drawEllipse(QPointF(gx + 9.5, gy - 9.5), 5.0, 5.0)

        painter.setPen(Qt.PenStyle.NoPen)
        for tr in self.sleigh_trail:
            painter.setBrush(QColor(255, 244, 196, int(210 * tr[3])))
            painter.drawEllipse(QPointF(tr[0], tr[1]), tr[2], tr[2])

        if not self.sleigh_active:
            return

        stride = math.sin(self.phase_time * 7.5) * 3.8
        wind_tilt = self.wind_strength * 10.0 * self.sleigh_dir + math.sin(
            self.phase_time * 3.8
        ) * (self.wind_strength * 4.2)

        painter.save()
        painter.translate(self.sleigh_x, self.sleigh_y)
        if self.sleigh_dir < 0:
            painter.scale(-1.0, 1.0)
        painter.rotate(max(-24.0, min(24.0, self.sleigh_angle + wind_tilt)))

        painter.setPen(QPen(QColor(245, 212, 92, 190), 1.2))
        painter.drawLine(QPointF(34, 2), QPointF(56, -2))
        painter.drawLine(QPointF(34, 5), QPointF(88, -3))

        self._draw_one_reindeer(painter, 56.0, -2.0, stride, is_lead=False)
        self._draw_one_reindeer(painter, 88.0, -3.0, -stride, is_lead=True)

        runner_pen = QPen(
            QColor("#ffd60a"), 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap
        )
        painter.setPen(runner_pen)
        painter.drawLine(QPointF(-8, 13), QPointF(36, 13))
        painter.drawLine(QPointF(36, 13), QPointF(43, 6))
        painter.drawLine(QPointF(4, 9), QPointF(4, 13))
        painter.drawLine(QPointF(28, 9), QPointF(28, 13))

        painter.setPen(QPen(QColor("#ffd60a"), 1.3))
        painter.setBrush(QColor("#b71c1c"))
        body = QPainterPath()
        body.moveTo(-5, -2)
        body.lineTo(34, -2)
        body.quadTo(30, 10, 22, 10)
        body.lineTo(4, 10)
        body.quadTo(-4, 10, -5, -2)
        body.closeSubpath()
        painter.drawPath(body)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#2e7d32"))
        painter.drawEllipse(QPointF(3, -3), 10.5, 8.0)
        painter.setPen(QPen(QColor("#ffd60a"), 1.6))
        painter.drawLine(QPointF(3, -11), QPointF(3, 5))

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#c62828"))
        painter.drawRoundedRect(QRectF(12, -12, 13, 12), 4, 4)
        painter.setBrush(QColor("#ffffff"))
        painter.drawRect(QRectF(12, -12, 13, 2.5))
        painter.setBrush(QColor("#212121"))
        painter.drawRect(QRectF(12, -6, 13, 2.2))

        painter.setBrush(QColor("#ffdfb8"))
        painter.drawEllipse(QPointF(18.5, -16), 4.6, 4.6)
        painter.setBrush(QColor("#ffffff"))
        painter.drawEllipse(QPointF(20.2, -14.2), 4.5, 3.6)
        painter.setBrush(QColor("#1c1c1e"))
        painter.drawEllipse(QPointF(20.5, -16.8), 1.1, 1.1)

        painter.setBrush(QColor("#c62828"))
        hat = QPainterPath()
        hat.moveTo(13.5, -18.5)
        hat.lineTo(18.0, -28.0)
        hat.lineTo(23.5, -18.5)
        hat.closeSubpath()
        painter.drawPath(hat)
        painter.setBrush(QColor("#ffffff"))
        painter.drawRoundedRect(QRectF(13.0, -20.0, 11.0, 3.0), 1.5, 1.5)
        painter.drawEllipse(QPointF(24.0, -21.0), 2.5, 2.5)

        painter.restore()

    def _draw_plow(self, painter: QPainter):
        if not self.plow_active:
            return
        py = self.surfaces[0].y - 10.0
        px = self.plow_x
        painter.save()
        painter.translate(px, py)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(0, 0, 0, 85))
        painter.drawEllipse(QPointF(0, 10), 26, 4)
        painter.setBrush(QColor("#f97316"))
        painter.drawRoundedRect(QRectF(-24, -12, 42, 15), 4, 4)
        painter.setBrush(QColor("#38bdf8"))
        painter.drawRoundedRect(QRectF(-12, -22, 18, 12), 3, 3)
        painter.setPen(QPen(QColor("#cbd5e1"), 2.0))
        painter.setBrush(QColor("#64748b"))
        blade = QPainterPath()
        blade.moveTo(18, -10)
        blade.lineTo(28, -4)
        blade.lineTo(26, 8)
        blade.lineTo(16, 4)
        blade.closeSubpath()
        painter.drawPath(blade)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#1e293b"))
        painter.drawEllipse(QPointF(-14, 4), 6.5, 6.5)
        painter.drawEllipse(QPointF(10, 4), 6.5, 6.5)
        painter.setBrush(QColor("#94a3b8"))
        painter.drawEllipse(QPointF(-14, 4), 2.5, 2.5)
        painter.drawEllipse(QPointF(10, 4), 2.5, 2.5)
        painter.restore()

    def _draw_snowman_and_penguin(self, painter: QPainter):
        pos = self._snowman_screen_pos()
        if pos is not None and self.snowman_data is not None:
            sx, sy = pos
            lift = -6.0 if self.dragging_snowman else 0.0
            paint_snowman_figure(
                painter,
                self.snowman_data["parts"],
                sx,
                sy + lift,
                scale=float(self.snowman_data.get("scale", 0.85)),
                tiers=int(self.snowman_data.get("tiers", 2)),
            )

        if self.penguin_active:
            px, py = self.penguin_x, self.penguin_y
            swing = math.sin(self.penguin_stride) * 3.5
            painter.save()
            painter.translate(px, py)
            if self.penguin_dir < 0:
                painter.scale(-1.0, 1.0)

            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(0, 0, 0, 80))
            painter.drawEllipse(QPointF(0, 1), 14.0, 3.5)

            painter.setBrush(QColor("#1e293b"))
            painter.drawEllipse(QPointF(0, -13), 10.5, 13.0)
            painter.setBrush(QColor("#f8fafc"))
            painter.drawEllipse(QPointF(2.5, -11.5), 6.5, 9.5)

            painter.setBrush(QColor("#ffffff"))
            painter.drawEllipse(QPointF(4.5, -20), 2.2, 2.2)
            painter.setBrush(QColor("#0f172a"))
            painter.drawEllipse(QPointF(5.0, -20), 1.0, 1.0)
            painter.setBrush(QColor("#f59e0b"))
            beak = QPainterPath()
            beak.moveTo(9.5, -18.5)
            beak.lineTo(15.5, -16.5)
            beak.lineTo(9.5, -14.5)
            beak.closeSubpath()
            painter.drawPath(beak)

            painter.setPen(
                QPen(
                    QColor("#f59e0b"),
                    2.2,
                    Qt.PenStyle.SolidLine,
                    Qt.PenCapStyle.RoundCap,
                )
            )
            painter.drawLine(QPointF(-3, -1), QPointF(-5 + swing, 2))
            painter.drawLine(QPointF(4, -1), QPointF(6 - swing, 2))
            painter.setPen(
                QPen(
                    QColor("#94a3b8"),
                    2.4,
                    Qt.PenStyle.SolidLine,
                    Qt.PenCapStyle.RoundCap,
                )
            )
            painter.drawLine(QPointF(9, -9), QPointF(18, -1))
            painter.restore()

    def _draw_manual_shovel(self, painter: QPainter):
        for bw in self.boom_waves:
            bx, by, br, _, ba = bw
            grad = QRadialGradient(QPointF(bx, by), br)
            grad.setColorAt(0.0, QColor(225, 245, 255, int(35 * ba)))
            grad.setColorAt(0.72, QColor(240, 249, 255, int(115 * ba)))
            grad.setColorAt(1.0, QColor(255, 255, 255, 0))
            painter.setPen(QPen(QColor(245, 252, 255, int(210 * ba)), 2.4))
            painter.setBrush(grad)
            painter.drawEllipse(QPointF(bx, by), br, br)

        painter.setPen(Qt.PenStyle.NoPen)
        for sp in self.sparks:
            sa = int(230 * sp[5])
            painter.setBrush(QColor(246, 250, 255, sa))
            painter.drawEllipse(QPointF(sp[0], sp[1]), sp[4], sp[4])

        if not self.shovel_mode:
            return

        cursor = QCursor.pos()
        mx, my = float(cursor.x()), float(cursor.y())

        painter.save()
        painter.translate(mx + 14, my - 6)
        painter.rotate(-22.0 + self.brush_swing * 18.0)

        painter.setPen(
            QPen(QColor("#b87333"), 4.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
        )
        painter.drawLine(QPointF(-20, 10), QPointF(18, -22))
        painter.setPen(
            QPen(QColor("#8b5a2b"), 3.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
        )
        painter.drawLine(QPointF(14, -24), QPointF(23, -19))

        painter.setPen(QPen(QColor("#d6e2ee"), 1.2))
        painter.setBrush(QColor("#78909c"))
        blade = QPainterPath()
        blade.moveTo(-24, 2)
        blade.lineTo(-3, -8)
        blade.lineTo(5, 6)
        blade.lineTo(-16, 15)
        blade.closeSubpath()
        painter.drawPath(blade)

        painter.restore()

    def paintEvent(self, _event):
        if not self.snow_enabled:
            return

        try:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

            if self.aurora_ribbon and self.graphics_level >= 1:
                self._draw_aurora_ribbon(painter)

            for surf in self.surfaces.values():
                self._draw_garland(painter, surf)
                self._draw_snow_cap(painter, surf)

            self._draw_plow(painter)
            self._draw_snowman_and_penguin(painter)
            self._draw_sleigh_and_gifts(painter)
            self._draw_manual_shovel(painter)

            if self.wind_strength > 0.68 and self.graphics_level >= 1:
                storm_alpha = int((self.wind_strength - 0.68) * 90)
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(QColor(215, 236, 255, min(32, storm_alpha)))
                painter.drawRect(QRectF(0, 0, self.screen_w, self.screen_h))

            if self.night_tint:
                hour = datetime.now().hour
                if hour >= 20 or hour < 7:
                    painter.setPen(Qt.PenStyle.NoPen)
                    painter.setBrush(QColor(186, 214, 248, 18))
                    painter.drawRect(QRectF(0, 0, self.screen_w, self.screen_h))

            base_alpha = int(78 + 168 * self.contrast)
            painter.setPen(Qt.PenStyle.NoPen)
            for f in self.flakes:
                fa = max(22, min(255, int(base_alpha * f[6])))
                layer = int(f[7]) if len(f) > 7 else 1
                kind = int(f[8]) if len(f) > 8 else 0
                sprite = self._sprite_bank.get((layer, kind))
                if sprite is not None and self.graphics_level >= 1:
                    draw_sz = float(sprite.width()) * (f[2] / (6.0 * (0.58, 0.96, 1.45)[layer]))
                    draw_sz = max(7.0, min(38.0, draw_sz))
                    painter.save()
                    painter.translate(f[0], f[1])
                    painter.rotate(math.degrees(f[5]) * 0.45)
                    painter.setOpacity(fa / 255.0)
                    target = QRectF(-draw_sz * 0.5, -draw_sz * 0.5, draw_sz, draw_sz)
                    painter.drawPixmap(target, sprite, QRectF(sprite.rect()))
                    painter.restore()
                else:
                    painter.setBrush(QColor(232, 244, 255, fa))
                    painter.drawEllipse(QPointF(f[0], f[1]), f[2], f[2])

            if self.frost_sparkles and self._sparkles:
                painter.save()
                for sx, sy, phase, _, sr in self._sparkles:
                    a = int(math.sin(phase) * 215)
                    if a <= 8:
                        continue
                    painter.setPen(
                        QPen(
                            QColor(235, 248, 255, a),
                            1.3,
                            Qt.PenStyle.SolidLine,
                            Qt.PenCapStyle.RoundCap,
                        )
                    )
                    painter.drawLine(QPointF(sx - sr, sy), QPointF(sx + sr, sy))
                    painter.drawLine(QPointF(sx, sy - sr), QPointF(sx, sy + sr))
                painter.restore()

            if self.show_ny_timer:
                self._draw_ny_countdown_badge(painter)
        except Exception:
            pass

    def set_ny_timer_visible(self, visible: bool):
        self.show_ny_timer = bool(visible)
        self.cfg["show_ny_timer"] = self.show_ny_timer
        save_overlay_config(self.cfg)
        self._apply_clickthrough_style()
        self.update()
        if callable(getattr(self, "on_ny_timer_changed", None)):
            self.on_ny_timer_changed(self.show_ny_timer)

    def _sync_ny_rects(self):
        if self.ny_timer_expanded:
            w, h = 344.0, 118.0
        else:
            w, h = 216.0, 34.0
        self._ny_pos_x = max(8.0, min(float(self.screen_w) - w - 8.0, self._ny_pos_x))
        self._ny_pos_y = max(8.0, min(float(self.screen_h) - h - 8.0, self._ny_pos_y))
        self._ny_badge_rect = QRectF(self._ny_pos_x, self._ny_pos_y, w, h)
        self._ny_close_rect = QRectF(self._ny_pos_x + w - 28.0, self._ny_pos_y + 6.0, 22.0, 22.0)

    def _draw_aurora_ribbon(self, painter: QPainter):
        painter.save()
        painter.setPen(Qt.PenStyle.NoPen)
        w = float(self.screen_w)
        bands = [
            (0.16, 0.56, 48.0, 145.0, QColor(34, 211, 153), 0.32),
            (0.46, 0.88, 62.0, 168.0, QColor(56, 189, 248), 0.42),
            (0.68, 0.98, 76.0, 152.0, QColor(168, 85, 247), 0.24),
        ]
        for start_f, end_f, base_y, ray_h, col, phase_off in bands:
            steps = 36
            x0 = w * start_f
            span_w = max(1.0, w * (end_f - start_f))
            for i in range(steps):
                t = i / max(1, steps - 1)
                env = math.sin(t * math.pi) ** 1.35
                if env < 0.05:
                    continue
                rx = x0 + t * span_w + math.sin(self.phase_time * 0.45 + t * 5.0 + phase_off) * 14.0
                wave = (
                    math.sin(t * 9.5 + self.phase_time * 0.7 + phase_off) * 16.0
                    + math.cos(t * 4.2 - self.phase_time * 0.35) * 10.0
                )
                top_y = max(12.0, base_y + wave)
                cur_h = ray_h * (0.62 + 0.48 * (0.5 + 0.5 * math.sin(t * 17.0 + self.phase_time * 1.1)))
                ray_w = (span_w / steps) * 1.65

                grad = QLinearGradient(rx, top_y, rx, top_y + cur_h)
                c_top = QColor(col)
                c_top.setAlpha(0)
                c_mid = QColor(col)
                c_mid.setAlpha(int(34 * env))
                c_bot = QColor(col)
                c_bot.setAlpha(0)
                grad.setColorAt(0.0, c_top)
                grad.setColorAt(0.28, c_mid)
                grad.setColorAt(1.0, c_bot)

                painter.setBrush(grad)
                painter.drawRoundedRect(QRectF(rx - ray_w * 0.5, top_y, ray_w, cur_h), ray_w * 0.5, 18.0)
        painter.restore()

    def _draw_ny_countdown_badge(self, painter: QPainter):
        self._sync_ny_rects()
        rect = self._ny_badge_rect
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(QPen(QColor(140, 205, 255, 110), 1.2))
        painter.setBrush(QColor(13, 19, 32, 228))
        painter.drawRoundedRect(rect, 12, 12)

        now = datetime.now()
        target = datetime(now.year + 1, 1, 1, 0, 0, 0)
        rem_sec = max(0, int((target - now).total_seconds()))
        days, rem = divmod(rem_sec, 86400)
        hours, rem = divmod(rem, 3600)
        minutes, seconds = divmod(rem, 60)

        if self.ny_timer_expanded:
            lbl_top = "NEW YEAR COUNTDOWN" if self.lang == "en" else "ДО НОВОГО ГОДА"
            painter.setPen(QColor("#93c5fd"))
            f_sub = QFont("Segoe UI", 9)
            f_sub.setBold(True)
            painter.setFont(f_sub)
            painter.drawText(
                QRectF(rect.left() + 14, rect.top() + 8, rect.width() - 46, 18),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                lbl_top,
            )

            main_txt = (
                f"{days}d  {hours:02d}:{minutes:02d}:{seconds:02d}"
                if self.lang == "en"
                else f"{days}д  {hours:02d}:{minutes:02d}:{seconds:02d}"
            )
            painter.setPen(QColor("#ffffff"))
            f_big = QFont("Segoe UI", 22)
            f_big.setBold(True)
            painter.setFont(f_big)
            painter.drawText(
                QRectF(rect.left() + 14, rect.top() + 30, rect.width() - 28, 48),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                main_txt,
            )

            hint_txt = (
                "Drag to move · Click to collapse"
                if self.lang == "en"
                else "Тяни за плашку · Клик — свернуть"
            )
            painter.setPen(QColor("#94a3b8"))
            f_hint = QFont("Segoe UI", 9)
            painter.setFont(f_hint)
            painter.drawText(
                QRectF(rect.left() + 14, rect.top() + 84, rect.width() - 28, 22),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                hint_txt,
            )
        else:
            text = format_new_year_countdown(now=now, lang=self.lang)
            painter.setPen(QColor("#f8fafc"))
            f = QFont("Segoe UI", 10)
            f.setBold(True)
            painter.setFont(f)
            painter.drawText(
                QRectF(rect.left() + 10, rect.top(), rect.width() - 36, rect.height()),
                Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
                text,
            )

        close_r = self._ny_close_rect
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(255, 255, 255, 28))
        painter.drawRoundedRect(close_r, 6, 6)
        painter.setPen(QPen(QColor("#e2e8f0"), 1.5))
        painter.drawLine(
            QPointF(close_r.left() + 6, close_r.top() + 6),
            QPointF(close_r.right() - 6, close_r.bottom() - 6),
        )
        painter.drawLine(
            QPointF(close_r.right() - 6, close_r.top() + 6),
            QPointF(close_r.left() + 6, close_r.bottom() - 6),
        )
        painter.restore()


class ControlPanel(QWidget):
    """Виджет управления: можно скрыть в фон или трей, но нельзя удалить из интерфейса."""

    def __init__(self, screen_rect, lang: str = "ru"):
        super().__init__()
        self.lang = lang if lang in I18N else "ru"
        self.setWindowTitle(APP_TITLE)
        self.setWindowIcon(create_app_icon())
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(304, 595)

        self.tree_widget = ChristmasTreeWidget(
            on_status_message=self._set_toast, lang=self.lang
        )
        self.snowman_widget = SnowmanBuilderWidget(
            on_place_snowman=self._on_place_snowman,
            on_remove_snowman=self._on_remove_snowman,
            on_status_message=self._set_toast,
            lang=self.lang,
        )
        self.overlay = SnowCanvas(
            screen_rect,
            on_shovel_changed=self._sync_shovel_btn_state,
            on_gift_opened=self.tree_widget.grant_gift_items,
            on_gift_timer_tick=self.tree_widget.set_gift_countdown_seconds,
            on_status_message=self._set_toast,
            on_plow_changed=self._sync_plow_btn_state,
            lang=self.lang,
        )
        self.overlay.on_ny_timer_changed = self._sync_ny_timer_checkbox

        avail = QApplication.primaryScreen().availableGeometry()
        full = QApplication.primaryScreen().geometry()
        x_pos = max(0, full.right() - self.width() - 12)
        y_pos = max(0, avail.bottom() - self.height() - 10)
        self.move(x_pos, y_pos)

        self._drag_pos = None
        self._last_release_url: str | None = None
        self._build_ui()
        self._build_tray()
        self.apply_language(self.lang)

        esc_shortcut = QShortcut(QKeySequence(Qt.Key.Key_Escape), self)
        esc_shortcut.activated.connect(self._exit_shovel_if_active)

        restore_shortcut = QShortcut(QKeySequence("Ctrl+Shift+S"), self.overlay)
        restore_shortcut.activated.connect(self.restore_widget)

    def _t(self, key: str, **kwargs):
        val = I18N[self.lang][key]
        if isinstance(val, str) and kwargs:
            return val.format(**kwargs)
        return val

    def _on_place_snowman(
        self, cfg: dict, announce: bool = True, keep_existing: bool = False
    ):
        self.overlay.set_snowman(cfg, announce=announce, keep_existing=keep_existing)

    def _on_remove_snowman(self):
        self.overlay.remove_snowman()

    def _build_tray(self):
        self.tray = QSystemTrayIcon(create_app_icon(), self)
        self.tray.setToolTip(f"{APP_TITLE} v{APP_VERSION}")
        self.tray_menu = QMenu()
        self.act_toggle_widget = self.tray_menu.addAction("")
        self.act_toggle_widget.triggered.connect(self._toggle_widget_visibility)
        self.act_tree = self.tray_menu.addAction("")
        self.act_tree.triggered.connect(self._toggle_tree_widget)
        self.act_snowman = self.tray_menu.addAction("")
        self.act_snowman.triggered.connect(self._toggle_snowman_widget)
        self.act_sleigh = self.tray_menu.addAction("")
        self.act_sleigh.triggered.connect(self.overlay.launch_sleigh_now)
        self.act_plow = self.tray_menu.addAction("")
        self.act_plow.triggered.connect(self.overlay.toggle_plow_now)
        self.act_clear = self.tray_menu.addAction("")
        self.act_clear.triggered.connect(self.overlay.clear_all_snow)
        self.tray_menu.addSeparator()
        self.act_exit = self.tray_menu.addAction("")
        self.act_exit.triggered.connect(QApplication.instance().quit)
        self.tray.setContextMenu(self.tray_menu)
        self.tray.activated.connect(self._on_tray_activated)
        self.tray.show()

    def _on_tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            if self.isVisible():
                self.hide_widget_only()
            else:
                self.restore_widget()

    def _toggle_widget_visibility(self):
        if self.isVisible():
            self.hide_widget_only()
        else:
            self.restore_widget()

    def apply_language(self, lang: str):
        if lang not in I18N:
            return
        self.lang = lang
        self.overlay.lang = lang
        self.tree_widget.set_language(lang)
        self.snowman_widget.set_language(lang)

        self.hide_btn.setText(self._t("hide_btn"))
        self.update_inline_btn.setText(self._t("update_btn_short"))
        self.update_inline_btn.setToolTip(self._t("check_updates"))
        self.snow_btn.setText(
            self._t("snow_on") if self.overlay.snow_enabled else self._t("snow_off")
        )
        self.pause_btn.setText(
            self._t("resume") if self.overlay.paused else self._t("pause")
        )
        self.contrast_label.setText(
            self._t("contrast", val=int(self.overlay.contrast * 100))
        )
        self.int_label.setText(self._t("flakes", val=self.overlay.intensity))
        self.wind_label.setText(
            self._t("wind", val=int(self.overlay.wind_strength * 100))
        )
        self.hq_label.setText(self._t("hq_label"))
        self.lang_label.setText(self._t("lang_label"))

        cur_hq = self.hq_combo.currentIndex()
        self.hq_combo.blockSignals(True)
        self.hq_combo.clear()
        self.hq_combo.addItem(self._t("hq_low"), 0)
        self.hq_combo.addItem(self._t("hq_med"), 1)
        self.hq_combo.addItem(self._t("hq_ultra"), 2)
        self.hq_combo.setCurrentIndex(max(0, min(2, cur_hq)))
        self.hq_combo.blockSignals(False)

        self.cb_win.setText(self._t("win_snow"))
        self.cb_garland.setText(self._t("garland_win"))
        self.cb_bokeh.setText(self._t("bokeh_mode"))
        self.cb_ny_timer.setText(self._t("ny_timer_toggle"))
        self.cb_night_tint.setText(self._t("night_tint"))
        self.cb_vortex.setText(self._t("cursor_vortex"))
        self.cb_aurora.setText(self._t("aurora_ribbon"))
        self.cb_sparkles.setText(self._t("frost_sparkles"))
        self.cb_autostart.setText(self._t("autostart_toggle"))
        self.cb_shortcut.setText(self._t("shortcut_toggle"))
        self.shovel_btn.setText(
            self._t("shovel_on") if self.overlay.shovel_mode else self._t("shovel_off")
        )
        self._sync_plow_btn_state(self.overlay.plow_active)
        self.sleigh_btn.setText(self._t("sleigh_btn"))
        self.tree_btn.setText(self._t("tree_btn"))
        self.snowman_btn.setText(self._t("snowman_btn"))
        self.clear_btn.setText(self._t("reset_btn"))
        self.toast_lbl.setText(self._t("toast_default"))

        if hasattr(self, "act_toggle_widget"):
            self.act_toggle_widget.setText(
                self._t("tray_hide_widget")
                if self.isVisible()
                else self._t("tray_show_widget")
            )
            self.act_tree.setText(self._t("tray_tree"))
            self.act_snowman.setText(self._t("tray_snowman"))
            self.act_sleigh.setText(self._t("tray_sleigh"))
            self.act_plow.setText(self._t("tray_plow"))
            self.act_clear.setText(self._t("tray_clear"))
            self.act_exit.setText(self._t("tray_exit"))

    def showEvent(self, event):
        super().showEvent(event)
        self.overlay.ignore_hwnds.add(int(self.winId()))
        self.overlay.ignore_hwnds.add(int(self.tree_widget.winId()))
        self.overlay.ignore_hwnds.add(int(self.snowman_widget.winId()))
        if hasattr(self, "act_toggle_widget"):
            self.act_toggle_widget.setText(self._t("tray_hide_widget"))
        self.raise_()

    def hideEvent(self, event):
        super().hideEvent(event)
        if hasattr(self, "act_toggle_widget"):
            self.act_toggle_widget.setText(self._t("tray_show_widget"))

    def hide_widget_only(self):
        self.hide()

    def restore_widget(self):
        self.show()
        self.raise_()

    def _sync_ny_timer_checkbox(self, visible: bool):
        cb = getattr(self, "cb_ny_timer", None)
        if cb is not None:
            cb.blockSignals(True)
            cb.setChecked(bool(visible))
            cb.blockSignals(False)

    def _sync_plow_btn_state(self, active: bool):
        btn = getattr(self, "plow_btn", None)
        if btn is not None:
            btn.setText(self._t("plow_stop_btn") if active else self._t("plow_btn"))
            btn.setProperty("active", bool(active))
            btn.style().unpolish(btn)
            btn.style().polish(btn)

    def _set_toast(self, text: str):
        self.toast_lbl.setText(text)

    def _exit_shovel_if_active(self):
        if self.overlay.shovel_mode:
            self.overlay.set_shovel_mode(False)
            self.raise_()

    def _check_updates_inline(self):
        self.update_inline_btn.setEnabled(False)
        self._set_toast(self._t("update_checking"))

        def worker():
            try:
                url = "https://api.github.com/repos/yarikfinik/NYsnow-desktop/releases/latest"
                req = urllib.request.Request(
                    url, headers={"User-Agent": f"NySnowDesktop/{APP_VERSION}"}
                )
                with urllib.request.urlopen(req, timeout=6) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                tag = str(data.get("tag_name", "")).lstrip("vV")
                if tag and tag != APP_VERSION:
                    self._last_release_url = data.get(
                        "html_url",
                        "https://github.com/yarikfinik/NYsnow-desktop/releases/latest",
                    )
                    QTimer.singleShot(
                        0,
                        lambda: self._on_inline_update_result(
                            self._t("update_avail", ver=tag), open_url=True
                        ),
                    )
                else:
                    QTimer.singleShot(
                        0,
                        lambda: self._on_inline_update_result(
                            self._t("update_latest", ver=APP_VERSION)
                        ),
                    )
            except Exception:
                QTimer.singleShot(
                    0, lambda: self._on_inline_update_result(self._t("update_err"))
                )

        threading.Thread(target=worker, daemon=True).start()

    def _on_inline_update_result(self, text: str, open_url: bool = False):
        self.update_inline_btn.setEnabled(True)
        self._set_toast(text)
        if open_url and self._last_release_url:
            webbrowser.open(self._last_release_url)

    def _on_toggle_autostart(self, checked: bool):
        ok = set_autostart_enabled(checked)
        if ok:
            self._set_toast(
                self._t("autostart_on_msg" if checked else "autostart_off_msg")
            )
        else:
            self.cb_autostart.blockSignals(True)
            self.cb_autostart.setChecked(not checked)
            self.cb_autostart.blockSignals(False)
            self._set_toast(self._t("autostart_err_msg"))

    def _on_toggle_shortcut(self, checked: bool):
        ok = set_desktop_shortcut(checked)
        if ok:
            self._set_toast(
                self._t("shortcut_on_msg" if checked else "shortcut_off_msg")
            )
        else:
            self.cb_shortcut.blockSignals(True)
            self.cb_shortcut.setChecked(not checked)
            self.cb_shortcut.blockSignals(False)
            self._set_toast(self._t("shortcut_err_msg"))

    def _build_ui(self):
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)

        card = QFrame()
        card.setObjectName("card")
        card.setStyleSheet(
            """
            QFrame#card {
                background-color: rgba(21, 26, 36, 242);
                border: 1px solid rgba(140, 205, 255, 48);
                border-radius: 14px;
            }
            QLabel {
                color: #f2f4f8;
                font-family: 'Segoe UI';
                font-size: 12px;
            }
            QCheckBox {
                color: #dce2ec;
                font-family: 'Segoe UI';
                font-size: 12px;
                spacing: 6px;
            }
            QComboBox {
                background-color: rgba(255, 255, 255, 22);
                color: #ffffff;
                border: 1px solid rgba(255, 255, 255, 28);
                border-radius: 7px;
                padding: 3px 8px;
                font-family: 'Segoe UI';
                font-size: 11px;
            }
            QPushButton {
                background-color: rgba(255, 255, 255, 22);
                color: #ffffff;
                border: 1px solid rgba(255, 255, 255, 28);
                border-radius: 8px;
                padding: 5px 8px;
                font-family: 'Segoe UI';
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 38);
            }
            QPushButton#primary {
                background-color: #2f7cf6;
                border: none;
            }
            QPushButton#primary:hover {
                background-color: #468dff;
            }
            QPushButton#updateInlineBtn {
                background-color: transparent;
                border: none;
                color: #7cc4ff;
                padding: 0px 4px;
                font-size: 12px;
                font-weight: 600;
            }
            QPushButton#updateInlineBtn:hover {
                color: #bce0ff;
            }
            QPushButton[active="true"] {
                background-color: #30b758;
                border: none;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(14, 11, 14, 11)
        layout.setSpacing(5)

        header = QHBoxLayout()
        header.setSpacing(2)
        title = QLabel(f"❄ {APP_TITLE} v{APP_VERSION}")
        title.setStyleSheet("font-size: 13px; font-weight: 600; color: #ffffff;")
        header.addWidget(title)

        self.update_inline_btn = QPushButton(self._t("update_btn_short"))
        self.update_inline_btn.setObjectName("updateInlineBtn")
        self.update_inline_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.update_inline_btn.setToolTip(self._t("check_updates"))
        self.update_inline_btn.clicked.connect(self._check_updates_inline)
        header.addWidget(self.update_inline_btn)

        header.addStretch()

        self.hide_btn = QPushButton(self._t("hide_btn"))
        self.hide_btn.setFixedHeight(23)
        self.hide_btn.clicked.connect(self.hide_widget_only)
        header.addWidget(self.hide_btn)
        layout.addLayout(header)

        toggle_row = QHBoxLayout()
        self.snow_btn = QPushButton(self._t("snow_on"))
        self.snow_btn.setObjectName("primary")
        self.snow_btn.clicked.connect(self._toggle_snow_enabled)
        toggle_row.addWidget(self.snow_btn)

        self.pause_btn = QPushButton(self._t("pause"))
        self.pause_btn.clicked.connect(self._toggle_pause)
        toggle_row.addWidget(self.pause_btn)
        layout.addLayout(toggle_row)

        c_pct = int(self.overlay.contrast * 100)
        self.contrast_label = QLabel(self._t("contrast", val=c_pct))
        layout.addWidget(self.contrast_label)
        contrast_slider = QSlider(Qt.Orientation.Horizontal)
        contrast_slider.setRange(15, 100)
        contrast_slider.setValue(c_pct)
        contrast_slider.valueChanged.connect(self._on_contrast)
        layout.addWidget(contrast_slider)

        self.int_label = QLabel(self._t("flakes", val=self.overlay.intensity))
        layout.addWidget(self.int_label)
        int_slider = QSlider(Qt.Orientation.Horizontal)
        int_slider.setRange(20, 220)
        int_slider.setValue(self.overlay.intensity)
        int_slider.valueChanged.connect(self._on_intensity)
        layout.addWidget(int_slider)

        w_pct = int(self.overlay.wind_strength * 100)
        self.wind_label = QLabel(self._t("wind", val=w_pct))
        layout.addWidget(self.wind_label)
        wind_slider = QSlider(Qt.Orientation.Horizontal)
        wind_slider.setRange(0, 100)
        wind_slider.setValue(w_pct)
        wind_slider.valueChanged.connect(self._on_wind)
        layout.addWidget(wind_slider)

        hq_row = QHBoxLayout()
        self.hq_label = QLabel(self._t("hq_label"))
        hq_row.addWidget(self.hq_label)
        self.hq_combo = QComboBox()
        self.hq_combo.addItem(self._t("hq_low"), 0)
        self.hq_combo.addItem(self._t("hq_med"), 1)
        self.hq_combo.addItem(self._t("hq_ultra"), 2)
        self.hq_combo.setCurrentIndex(1)
        self.hq_combo.currentIndexChanged.connect(self._on_hq_changed)
        hq_row.addWidget(self.hq_combo)
        layout.addLayout(hq_row)

        lang_row = QHBoxLayout()
        self.lang_label = QLabel(self._t("lang_label"))
        lang_row.addWidget(self.lang_label)
        self.lang_combo = QComboBox()
        self.lang_combo.addItem("Русский", "ru")
        self.lang_combo.addItem("English", "en")
        self.lang_combo.setCurrentIndex(0 if self.lang == "ru" else 1)
        self.lang_combo.currentIndexChanged.connect(self._on_lang_changed)
        lang_row.addWidget(self.lang_combo)
        layout.addLayout(lang_row)

        self.cb_win = QCheckBox(self._t("win_snow"))
        self.cb_win.setChecked(True)
        self.cb_win.toggled.connect(self._on_toggle_windows)
        layout.addWidget(self.cb_win)

        self.cb_garland = QCheckBox(self._t("garland_win"))
        self.cb_garland.setChecked(True)
        self.cb_garland.toggled.connect(self._on_toggle_garlands)
        layout.addWidget(self.cb_garland)

        self.cb_bokeh = QCheckBox(self._t("bokeh_mode"))
        self.cb_bokeh.setChecked(False)
        self.cb_bokeh.toggled.connect(self._on_toggle_bokeh)
        layout.addWidget(self.cb_bokeh)

        self.cb_ny_timer = QCheckBox(self._t("ny_timer_toggle"))
        self.cb_ny_timer.setChecked(self.overlay.show_ny_timer)
        self.cb_ny_timer.toggled.connect(self.overlay.set_ny_timer_visible)
        layout.addWidget(self.cb_ny_timer)

        self.cb_night_tint = QCheckBox(self._t("night_tint"))
        self.cb_night_tint.setChecked(self.overlay.night_tint)
        self.cb_night_tint.toggled.connect(self._on_toggle_night_tint)
        layout.addWidget(self.cb_night_tint)

        self.cb_vortex = QCheckBox(self._t("cursor_vortex"))
        self.cb_vortex.setChecked(self.overlay.cursor_vortex)
        self.cb_vortex.toggled.connect(self._on_toggle_vortex)
        layout.addWidget(self.cb_vortex)

        self.cb_aurora = QCheckBox(self._t("aurora_ribbon"))
        self.cb_aurora.setChecked(self.overlay.aurora_ribbon)
        self.cb_aurora.toggled.connect(self._on_toggle_aurora)
        layout.addWidget(self.cb_aurora)

        self.cb_sparkles = QCheckBox(self._t("frost_sparkles"))
        self.cb_sparkles.setChecked(self.overlay.frost_sparkles)
        self.cb_sparkles.toggled.connect(self._on_toggle_sparkles)
        layout.addWidget(self.cb_sparkles)

        self.cb_autostart = QCheckBox(self._t("autostart_toggle"))
        self.cb_autostart.setChecked(is_autostart_enabled())
        self.cb_autostart.toggled.connect(self._on_toggle_autostart)
        layout.addWidget(self.cb_autostart)

        self.cb_shortcut = QCheckBox(self._t("shortcut_toggle"))
        self.cb_shortcut.setChecked(has_desktop_shortcut())
        self.cb_shortcut.toggled.connect(self._on_toggle_shortcut)
        layout.addWidget(self.cb_shortcut)

        action_row = QHBoxLayout()
        self.shovel_btn = QPushButton(self._t("shovel_off"))
        self.shovel_btn.setProperty("active", False)
        self.shovel_btn.clicked.connect(self._toggle_shovel)
        action_row.addWidget(self.shovel_btn)

        self.plow_btn = QPushButton(self._t("plow_btn"))
        self.plow_btn.setProperty("active", False)
        self.plow_btn.clicked.connect(self.overlay.toggle_plow_now)
        action_row.addWidget(self.plow_btn)

        self.sleigh_btn = QPushButton(self._t("sleigh_btn"))
        self.sleigh_btn.clicked.connect(self.overlay.launch_sleigh_now)
        action_row.addWidget(self.sleigh_btn)
        layout.addLayout(action_row)

        decor_row = QHBoxLayout()
        self.tree_btn = QPushButton(self._t("tree_btn"))
        self.tree_btn.setObjectName("primary")
        self.tree_btn.clicked.connect(self._toggle_tree_widget)
        decor_row.addWidget(self.tree_btn)

        self.snowman_btn = QPushButton(self._t("snowman_btn"))
        self.snowman_btn.clicked.connect(self._toggle_snowman_widget)
        decor_row.addWidget(self.snowman_btn)
        layout.addLayout(decor_row)

        self.clear_btn = QPushButton(self._t("reset_btn"))
        self.clear_btn.clicked.connect(self.overlay.clear_all_snow)
        layout.addWidget(self.clear_btn)

        self.toast_lbl = QLabel(self._t("toast_default"))
        self.toast_lbl.setStyleSheet("color: #90a4ae; font-size: 11px;")
        layout.addWidget(self.toast_lbl)

        root_layout.addWidget(card)

    def _on_hq_changed(self, _idx: int):
        lvl = self.hq_combo.currentData()
        self.overlay.graphics_level = int(lvl if lvl is not None else 1)
        self.overlay._sync_flake_count()
        self.overlay.update()

    def _on_lang_changed(self, _idx: int):
        new_lang = self.lang_combo.currentData() or "ru"
        self.overlay.cfg["lang"] = new_lang
        save_overlay_config(self.overlay.cfg)
        self.apply_language(new_lang)

    def _toggle_tree_widget(self):
        if self.tree_widget.isVisible():
            self.tree_widget.hide()
        else:
            self.tree_widget.show()
            self.tree_widget.raise_()
            self.raise_()

    def _toggle_snowman_widget(self):
        if self.snowman_widget.isVisible():
            self.snowman_widget.hide()
        else:
            self.snowman_widget.show()
            self.snowman_widget.raise_()
            self.raise_()

    def _sync_shovel_btn_state(self, active: bool):
        self.shovel_btn.setText(
            self._t("shovel_on") if active else self._t("shovel_off")
        )
        self.shovel_btn.setProperty("active", bool(active))
        self.shovel_btn.style().unpolish(self.shovel_btn)
        self.shovel_btn.style().polish(self.shovel_btn)
        self.raise_()

    def _toggle_snow_enabled(self):
        next_state = not self.overlay.snow_enabled
        self.overlay.set_snow_enabled(next_state)
        self.snow_btn.setText(self._t("snow_on") if next_state else self._t("snow_off"))
        self.pause_btn.setText(self._t("pause"))
        if not next_state:
            self._sync_shovel_btn_state(False)

    def _toggle_pause(self):
        if not self.overlay.snow_enabled:
            return
        self.overlay.paused = not self.overlay.paused
        self.pause_btn.setText(
            self._t("resume") if self.overlay.paused else self._t("pause")
        )

    def _on_contrast(self, val: int):
        self.overlay.contrast = val / 100.0
        self.contrast_label.setText(self._t("contrast", val=val))

    def _on_intensity(self, val: int):
        self.overlay.intensity = val
        self.int_label.setText(self._t("flakes", val=val))
        self.overlay._sync_flake_count()

    def _on_wind(self, val: int):
        self.overlay.wind_strength = val / 100.0
        self.wind_label.setText(self._t("wind", val=val))
        self.overlay._sync_flake_count()
        if val >= 75:
            self._set_toast(self._t("storm_msg"))

    def _on_toggle_windows(self, checked: bool):
        self.overlay.accumulate_on_windows = checked
        self.overlay._refresh_windows()

    def _on_toggle_garlands(self, checked: bool):
        self.overlay.show_garlands = checked

    def _on_toggle_bokeh(self, checked: bool):
        self.overlay.bokeh_mode = checked
        self.overlay.update()

    def _on_toggle_night_tint(self, checked: bool):
        self.overlay.night_tint = checked
        self.overlay.cfg["night_tint"] = checked
        save_overlay_config(self.overlay.cfg)
        self.overlay.update()

    def _on_toggle_vortex(self, checked: bool):
        self.overlay.cursor_vortex = checked
        self.overlay.cfg["cursor_vortex"] = checked
        save_overlay_config(self.overlay.cfg)

    def _on_toggle_aurora(self, checked: bool):
        self.overlay.aurora_ribbon = checked
        self.overlay.cfg["aurora_ribbon"] = checked
        save_overlay_config(self.overlay.cfg)
        self.overlay.update()

    def _on_toggle_sparkles(self, checked: bool):
        self.overlay.frost_sparkles = checked
        self.overlay.cfg["frost_sparkles"] = checked
        save_overlay_config(self.overlay.cfg)
        self.overlay.update()

    def _toggle_shovel(self):
        next_mode = not self.overlay.shovel_mode
        if next_mode and not self.overlay.snow_enabled:
            self.overlay.set_snow_enabled(True)
            self.snow_btn.setText(self._t("snow_on"))
        self.overlay.set_shovel_mode(next_mode)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = (
                event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)

    def mouseReleaseEvent(self, _event):
        self._drag_pos = None


class WelcomeIntroWindow(QWidget):
    """Стартовое окно с оформленной подписью разработчика, соцсетями и кнопкой НАЧИНАЕМ."""

    def __init__(self, on_start_with_lang, initial_lang: str = "ru"):
        super().__init__()
        self.on_start_with_lang = on_start_with_lang
        self.lang = initial_lang if initial_lang in I18N else "ru"

        self.setWindowTitle(f"{APP_TITLE} v{APP_VERSION} — Intro")
        self.setWindowIcon(create_app_icon())
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(436, 380)

        avail = QApplication.primaryScreen().availableGeometry()
        self.move(
            avail.center().x() - self.width() // 2,
            avail.center().y() - self.height() // 2,
        )
        self._drag_pos = None
        self._build_ui()
        self._refresh_lang()

    def _t(self, key: str, **kwargs):
        val = I18N[self.lang][key]
        if isinstance(val, str) and kwargs:
            return val.format(**kwargs)
        return val

    def _refresh_lang(self):
        self.header_lbl.setText(self._t("intro_title"))
        self.dev_role_lbl.setText(self._t("developer"))
        self.dev_name_lbl.setText(AUTHOR_DISPLAY)
        socials_html = " · ".join(
            f'<a href="{url}" style="color: #7cc4ff; text-decoration: none;">{name}</a>'
            for name, url in SOCIAL_LINKS
        )
        self.socials_lbl.setText(socials_html)
        self.socials_lbl.setTextFormat(Qt.TextFormat.RichText)
        self.socials_lbl.setOpenExternalLinks(True)
        self.about_lbl.setText(f"{self._t('about_label')}: {self._t('about_text')}")
        self.note_lbl.setText(self._t("widget_note"))
        self.start_btn.setText(self._t("start_btn"))
        if hasattr(self, "update_btn"):
            self.update_btn.setText(self._t("check_updates"))

    def _build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)

        card = QFrame()
        card.setObjectName("introCard")
        card.setStyleSheet(
            """
            QFrame#introCard {
                background-color: rgba(18, 23, 34, 248);
                border: 1px solid rgba(140, 205, 255, 52);
                border-radius: 16px;
            }
            QFrame#devBanner {
                background-color: rgba(47, 124, 246, 22);
                border: 1px solid rgba(130, 204, 255, 65);
                border-radius: 11px;
            }
            QLabel {
                color: #f2f4f8;
                font-family: 'Segoe UI';
                font-size: 12px;
            }
            QComboBox {
                background-color: rgba(255, 255, 255, 22);
                color: #ffffff;
                border: 1px solid rgba(255, 255, 255, 28);
                border-radius: 7px;
                padding: 3px 8px;
                font-family: 'Segoe UI';
                font-size: 11px;
            }
            QPushButton#launchBtn {
                background-color: #2f7cf6;
                color: #ffffff;
                border: none;
                border-radius: 9px;
                padding: 9px 14px;
                font-family: 'Segoe UI';
                font-size: 13px;
                font-weight: 700;
            }
            QPushButton#launchBtn:hover {
                background-color: #468dff;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(8)

        top_row = QHBoxLayout()
        self.header_lbl = QLabel(self._t("intro_title"))
        self.header_lbl.setStyleSheet(
            "font-size: 16px; font-weight: 700; color: #ffffff;"
        )
        top_row.addWidget(self.header_lbl)
        top_row.addStretch()

        self.lang_box = QComboBox()
        self.lang_box.addItem("RU", "ru")
        self.lang_box.addItem("EN", "en")
        self.lang_box.setCurrentIndex(0 if self.lang == "ru" else 1)
        self.lang_box.currentIndexChanged.connect(self._on_lang_select)
        top_row.addWidget(self.lang_box)
        layout.addLayout(top_row)

        dev_banner = QFrame()
        dev_banner.setObjectName("devBanner")
        dev_layout = QVBoxLayout(dev_banner)
        dev_layout.setContentsMargins(12, 8, 12, 8)
        dev_layout.setSpacing(2)

        self.dev_role_lbl = QLabel()
        self.dev_role_lbl.setStyleSheet(
            "color: #93c5fd; font-size: 11px; letter-spacing: 0.5px;"
        )
        dev_layout.addWidget(self.dev_role_lbl)

        self.dev_name_lbl = QLabel()
        script_font = QFont("Georgia", 13)
        script_font.setItalic(True)
        script_font.setBold(True)
        self.dev_name_lbl.setFont(script_font)
        self.dev_name_lbl.setStyleSheet("color: #f8fafc;")
        dev_layout.addWidget(self.dev_name_lbl)
        layout.addWidget(dev_banner)

        self.socials_lbl = QLabel()
        self.socials_lbl.setWordWrap(True)
        self.socials_lbl.setStyleSheet("color: #cfd8dc; font-size: 11px;")
        layout.addWidget(self.socials_lbl)

        self.about_lbl = QLabel()
        self.about_lbl.setWordWrap(True)
        self.about_lbl.setStyleSheet("color: #e2e8f0; font-size: 12px;")
        layout.addWidget(self.about_lbl)

        self.note_lbl = QLabel()
        self.note_lbl.setStyleSheet("color: #90a4ae; font-size: 11px;")
        layout.addWidget(self.note_lbl)

        layout.addStretch()

        self.update_btn = QPushButton(self._t("check_updates"))
        self.update_btn.clicked.connect(self._check_updates)
        layout.addWidget(self.update_btn)

        self.start_btn = QPushButton(self._t("start_btn"))
        self.start_btn.setObjectName("launchBtn")
        self.start_btn.clicked.connect(self._open_and_close)
        layout.addWidget(self.start_btn)

        outer.addWidget(card)

    def _check_updates(self):
        self.update_btn.setEnabled(False)
        self.update_btn.setText("...")

        def worker():
            try:
                url = "https://api.github.com/repos/yarikfinik/NYsnow-desktop/releases/latest"
                req = urllib.request.Request(
                    url, headers={"User-Agent": f"NySnowDesktop/{APP_VERSION}"}
                )
                with urllib.request.urlopen(req, timeout=6) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                tag = str(data.get("tag_name", "")).lstrip("vV")
                if tag and tag != APP_VERSION:
                    self._last_release_url = data.get(
                        "html_url",
                        "https://github.com/yarikfinik/NYsnow-desktop/releases/latest",
                    )
                    QTimer.singleShot(
                        0,
                        lambda: self._on_update_result(
                            self._t("update_avail", ver=tag), open_url=True
                        ),
                    )
                else:
                    QTimer.singleShot(
                        0,
                        lambda: self._on_update_result(
                            self._t("update_latest", ver=APP_VERSION)
                        ),
                    )
            except Exception:
                QTimer.singleShot(
                    0, lambda: self._on_update_result(self._t("update_err"))
                )

        threading.Thread(target=worker, daemon=True).start()

    def _on_update_result(self, text: str, open_url: bool = False):
        self.update_btn.setEnabled(True)
        self.update_btn.setText(text)
        if open_url and getattr(self, "_last_release_url", None):
            webbrowser.open(self._last_release_url)

    def _on_lang_select(self, _idx: int):
        self.lang = self.lang_box.currentData() or "ru"
        self._refresh_lang()

    def _open_and_close(self):
        if callable(self.on_start_with_lang):
            self.on_start_with_lang(self.lang)
        self.close()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = (
                event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)

    def mouseReleaseEvent(self, _event):
        self._drag_pos = None


def main():
    if sys.platform == "win32":
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass
    app = QApplication(sys.argv)
    app.setApplicationName(APP_TITLE)
    app.setWindowIcon(create_app_icon())
    app.setQuitOnLastWindowClosed(False)

    screen_rect = app.primaryScreen().geometry()
    panel = ControlPanel(screen_rect, lang="ru")

    def start_widget(chosen_lang: str):
        panel.overlay.cfg["lang"] = chosen_lang
        save_overlay_config(panel.overlay.cfg)
        panel.lang_combo.blockSignals(True)
        panel.lang_combo.setCurrentIndex(0 if chosen_lang == "ru" else 1)
        panel.lang_combo.blockSignals(False)
        panel.apply_language(chosen_lang)
        panel.overlay.show()
        panel.show()
        panel.overlay.trigger_start_winter_boom()

    initial_lang = panel.overlay.cfg.get("lang", "ru")
    if initial_lang not in I18N:
        initial_lang = "ru"
    intro = WelcomeIntroWindow(on_start_with_lang=start_widget, initial_lang=initial_lang)
    intro.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
