import os
import sys
import urllib.request
from pathlib import Path
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

DIRECT_EXE_URL = os.environ.get(
    "NYSNOW_EXE_URL",
    "https://github.com/yarikfinik/NYsnow-desktop/releases/latest/download/NySnowDesktop.exe",
)
RELEASES_PAGE_URL = "https://github.com/yarikfinik/NYsnow-desktop/releases/latest"

def _base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


class DownloadThread(QThread):
    progress = pyqtSignal(int)
    done = pyqtSignal(bool, str)

    def __init__(self, url: str, target_path: Path):
        super().__init__()
        self.url = url
        self.target_path = target_path

    def run(self):
        try:
            self.target_path.parent.mkdir(parents=True, exist_ok=True)
            req = urllib.request.Request(
                self.url, headers={"User-Agent": "NySnow-Setup-Helper/1.0"}
            )
            with urllib.request.urlopen(req, timeout=25) as resp:
                total = int(resp.headers.get("Content-Length") or 0)
                downloaded = 0
                tmp_path = self.target_path.with_suffix(".part")
                with open(tmp_path, "wb") as out:
                    while True:
                        chunk = resp.read(65536)
                        if not chunk:
                            break
                        out.write(chunk)
                        downloaded += len(chunk)
                        if total > 0:
                            self.progress.emit(min(100, int(downloaded * 100 / total)))
                        else:
                            self.progress.emit(50)
                tmp_path.replace(self.target_path)
            self.progress.emit(100)
            self.done.emit(True, str(self.target_path))
        except Exception as e:
            self.done.emit(False, str(e))


class SetupAssistant(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NySnow Desktop — Помощник установки")
        self.setFixedSize(460, 310)
        self.target_dir = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "NySnow Desktop"
        self.dl_thread = None
        self._build_ui()
        self._check_local_bundle()

    def _build_ui(self):
        self.setStyleSheet(
            """
            QWidget { background-color: #111827; color: #f3f4f6; font-family: 'Segoe UI'; }
            QFrame#box { background-color: #1f2937; border: 1px solid #374151; border-radius: 12px; }
            QPushButton#mainBtn {
                background-color: #2563eb; color: white; border: none; border-radius: 8px;
                padding: 11px 16px; font-size: 14px; font-weight: 700;
            }
            QPushButton#mainBtn:hover { background-color: #3b82f6; }
            QPushButton#secBtn {
                background-color: #374151; color: #e5e7eb; border: none; border-radius: 8px;
                padding: 8px 12px; font-size: 12px;
            }
            QProgressBar {
                background-color: #0f172a; border: 1px solid #334151; border-radius: 6px;
                height: 18px; text-align: center;
            }
            QProgressBar::chunk { background-color: #22c55e; border-radius: 5px; }
            """
        )
        root = QVBoxLayout(self)
        root.setContentsMargins(18, 18, 18, 18)
        root.setSpacing(10)

        title = QLabel("❄ NySnow Desktop — Установка")
        f = QFont("Segoe UI", 16)
        f.setBold(True)
        title.setFont(f)
        root.addWidget(title)

        box = QFrame()
        box.setObjectName("box")
        bl = QVBoxLayout(box)
        bl.setContentsMargins(14, 12, 14, 12)
        bl.setSpacing(6)

        self.step_lbl = QLabel("Шаг 1 из 2: Скачиваем и ставим приложение в 1 клик")
        self.step_lbl.setStyleSheet("color: #93c5fd; font-weight: 600;")
        bl.addWidget(self.step_lbl)

        self.dir_lbl = QLabel(f"Папка: {self.target_dir}")
        self.dir_lbl.setStyleSheet("color: #9ca3af; font-size: 11px;")
        self.dir_lbl.setWordWrap(True)
        bl.addWidget(self.dir_lbl)

        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        bl.addWidget(self.progress)

        self.status_lbl = QLabel("Нажми кнопку ниже — я сам скачаю и запущу.")
        self.status_lbl.setStyleSheet("color: #d1d5db; font-size: 12px;")
        self.status_lbl.setWordWrap(True)
        bl.addWidget(self.status_lbl)

        root.addWidget(box)

        row_dir = QHBoxLayout()
        change_btn = QPushButton("Изменить папку")
        change_btn.setObjectName("secBtn")
        change_btn.clicked.connect(self._pick_dir)
        row_dir.addWidget(change_btn)

        open_rel_btn = QPushButton("Открыть страницу релизов")
        open_rel_btn.setObjectName("secBtn")
        open_rel_btn.clicked.connect(self._open_releases)
        row_dir.addWidget(open_rel_btn)
        root.addLayout(row_dir)

        self.action_btn = QPushButton("СКАЧАТЬ И УСТАНОВИТЬ")
        self.action_btn.setObjectName("mainBtn")
        self.action_btn.clicked.connect(self._start_action)
        root.addWidget(self.action_btn)

    def _check_local_bundle(self):
        local_exe = _base_dir() / "NySnowDesktop.exe"
        if local_exe.exists():
            self.step_lbl.setText("Готово к установке: файл найден рядом с установщиком")
            self.status_lbl.setText("Нажми «УСТАНОВИТЬ И ЗАПУСТИТЬ».")
            self.action_btn.setText("УСТАНОВИТЬ И ЗАПУСТИТЬ")

    def _pick_dir(self):
        chosen = QFileDialog.getExistingDirectory(self, "Выбери папку установки", str(self.target_dir))
        if chosen:
            self.target_dir = Path(chosen) / "NySnow Desktop"
            self.dir_lbl.setText(f"Папка: {self.target_dir}")

    def _open_releases(self):
        import webbrowser
        webbrowser.open(RELEASES_PAGE_URL)

    def _start_action(self):
        local_exe = _base_dir() / "NySnowDesktop.exe"
        dest_exe = self.target_dir / "NySnowDesktop.exe"
        if local_exe.exists():
            self.target_dir.mkdir(parents=True, exist_ok=True)
            dest_exe.write_bytes(local_exe.read_bytes())
            self.progress.setValue(100)
            self._launch_exe(dest_exe)
            return

        self.action_btn.setEnabled(False)
        self.step_lbl.setText("Шаг 1 из 2: Скачиваю NySnowDesktop.exe...")
        self.status_lbl.setText("Подожди пару секунд, не закрывай окно.")
        self.dl_thread = DownloadThread(DIRECT_EXE_URL, dest_exe)
        self.dl_thread.progress.connect(self.progress.setValue)
        self.dl_thread.done.connect(self._on_download_done)
        self.dl_thread.start()

    def _on_download_done(self, ok: bool, info: str):
        self.action_btn.setEnabled(True)
        if not ok:
            self.step_lbl.setText("Не удалось скачать автоматически")
            self.status_lbl.setText(
                f"Ошибка: {info}\nНажми «Открыть страницу релизов» и скачай NySnowDesktop.exe вручную."
            )
            return
        self.step_lbl.setText("Шаг 2 из 2: Скачано! Запускаю...")
        self._launch_exe(Path(info))

    def _launch_exe(self, exe_path: Path):
        try:
            os.startfile(str(exe_path))  # type: ignore[attr-defined]
            self.status_lbl.setText(f"Запущено: {exe_path}")
            self.action_btn.setText("ЗАПУЩЕНО (ЗАКРЫТЬ)")
            self.action_btn.clicked.disconnect()
            self.action_btn.clicked.connect(self.close)
        except Exception as e:
            self.status_lbl.setText(f"Файл сохранён: {exe_path}\nЗапусти его вручную ({e}).")


def main():
    app = QApplication(sys.argv)
    w = SetupAssistant()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
