import json
import time
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path

try:
    from packaging.version import InvalidVersion, Version
except ImportError:
    Version = None
    InvalidVersion = Exception

try:
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    tk = None
    messagebox = None


CACHE_PATH = Path("update_check_cache.json")


def _parse_version(version_str: str):
    cleaned = version_str.strip().lstrip("vV")
    if Version is not None:
        try:
            return Version(cleaned)
        except InvalidVersion:
            pass

    parts = []
    for chunk in cleaned.split("-")[0].split("."):
        digits = "".join(ch for ch in chunk if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts)


def _load_cache() -> dict:
    if not CACHE_PATH.exists():
        return {}
    try:
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_cache(data: dict) -> None:
    try:
        CACHE_PATH.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    except Exception:
        pass


def check_github_release(
    owner: str,
    repo: str,
    current_version: str,
    timeout: float = 3.0,
    cache_ttl_sec: int = 3600,
) -> dict | None:
    """
    Проверяет последний релиз на GitHub.
    Возвращает dict с данными релиза, если найдена версия новее current_version.
    При ошибке сети, кэш-хите или отсутствии обновлений возвращает None.
    """
    cache_key = f"{owner}/{repo}"
    cache = _load_cache()
    entry = cache.get(cache_key)
    now = time.time()

    release = None
    if entry and (now - entry.get("ts", 0)) < cache_ttl_sec:
        release = entry.get("release")
    else:
        url = f"https://api.github.com/repos/{owner}/{repo}/releases/latest"
        req = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": f"{repo}-updater",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                release = json.loads(resp.read().decode("utf-8"))
            cache[cache_key] = {"ts": now, "release": release}
            _save_cache(cache)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, Exception):
            return None

    if not release or release.get("draft") or release.get("prerelease"):
        return None

    tag = (release.get("tag_name") or "").strip()
    if not tag:
        return None

    try:
        is_newer = _parse_version(tag) > _parse_version(current_version)
    except Exception:
        is_newer = tag.lstrip("vV") != current_version.lstrip("vV")

    if not is_newer:
        return None

    return {
        "version": tag,
        "name": release.get("name") or tag,
        "url": release.get("html_url") or f"https://github.com/{owner}/{repo}/releases",
        "notes": (release.get("body") or "").strip(),
    }


def _prompt_gui(info: dict, current_version: str) -> bool:
    if tk is None or messagebox is None:
        return _prompt_cli(info, current_version)

    notes = info["notes"]
    preview = notes[:400] + ("..." if len(notes) > 400 else "")
    message = (
        f"Доступна новая версия: {info['version']} (текущая: {current_version})\n"
        f"Релиз: {info['name']}\n\n"
        f"{preview or 'Описание изменений отсутствует.'}\n\n"
        f"Открыть страницу загрузки в браузере?"
    )

    root = tk.Tk()
    root.withdraw()
    try:
        open_browser = messagebox.askyesno("Доступно обновление", message)
        if open_browser and info.get("url"):
            webbrowser.open(info["url"])
            return False
        return True
    finally:
        root.destroy()


def _prompt_cli(info: dict, current_version: str) -> bool:
    print(f"[UPDATE] Найдена версия {info['version']} (текущая: {current_version})")
    print(f"[UPDATE] Ссылка: {info['url']}")
    if info["notes"]:
        print(f"[UPDATE] Изменения:\n{info['notes'][:400]}")
    choice = input("Открыть страницу релиза и выйти для обновления? [y/N]: ").strip().lower()
    if choice in ("y", "yes", "д", "да"):
        if info.get("url"):
            webbrowser.open(info["url"])
        return False
    return True


def prelaunch_update_prompt(
    owner: str,
    repo: str,
    current_version: str,
    gui: bool = True,
    timeout: float = 3.0,
    cache_ttl_sec: int = 3600,
) -> bool:
    """
    Вызывать ДО запуска основного приложения.
    Возвращает True, если можно запускать приложение; False — если пользователь решил обновиться/выйти.
    """
    info = check_github_release(
        owner=owner,
        repo=repo,
        current_version=current_version,
        timeout=timeout,
        cache_ttl_sec=cache_ttl_sec,
    )
    if not info:
        return True

    if gui:
        return _prompt_gui(info, current_version)
    return _prompt_cli(info, current_version)


def main() -> None:
    owner = "yarikfinik"
    repo = "NYsnow-desktop"
    current_version = "v3.3.2-hotfix"

    can_start = prelaunch_update_prompt(
        owner=owner,
        repo=repo,
        current_version=current_version,
        gui=True,
    )
    if not can_start:
        print("Запуск отменён: откройте страницу обновления.")
        return

    print("Запуск основного приложения...")


if __name__ == "__main__":
    main()
