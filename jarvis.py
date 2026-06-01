# import base64 — підключає модуль для роботи із зображеннями у форматі Base64.
import base64
# import datetime as _dt — потрібен для отримання поточної дати й часу.
import datetime as _dt
# import json — читає і записує налаштування, історію та команди у JSON-файлах.
import json
# import hashlib — створює хеш пароля, щоб пароль не зберігався відкритим текстом.
import hashlib
# import secrets — генерує випадкову сіль для безпечнішого збереження пароля.
import secrets
# import os — дає доступ до шляхів, папок і функцій операційної системи.
import os
# import platform — визначає операційну систему, на якій запущено програму.
import platform
# import queue — створює чергу повідомлень між потоками програми.
import queue
# import re — використовується для пошуку та обробки тексту через регулярні вирази.
import re
# import subprocess — запускає зовнішні програми та системні команди Windows.
import subprocess
# import threading — запускає голосове розпізнавання і фонові задачі окремо від GUI.
import threading
# import time — потрібен для пауз, таймерів і збереження часу подій.
import time
# import urllib.error — обробляє помилки під час запитів до сайтів або Ollama.
import urllib.error
# import urllib.parse — кодує текст пошукового запиту для Google або YouTube.
import urllib.parse
# import urllib.request — надсилає HTTP-запити, зокрема до локального сервера Ollama.
import urllib.request
# import webbrowser — відкриває сайти у браузері за замовчуванням.
import webbrowser
# from dataclasses import dataclass — спрощує створення класів для збереження результатів команд.
from dataclasses import dataclass
# from difflib import SequenceMatcher — порівнює схожість фраз для Smart Understanding.
from difflib import SequenceMatcher
# from pathlib import Path — зручно працює зі шляхами до файлів і папок.
from pathlib import Path
# from typing import ... — додає підказки типів для кращого розуміння коду.
from typing import Callable, Dict, List, Optional, Tuple
# import tkinter as tk — підключає бібліотеку для створення графічного інтерфейсу.
import tkinter as tk
# from tkinter import messagebox, ttk, filedialog — додає вікна повідомлень, елементи інтерфейсу і вибір файлів.
from tkinter import messagebox, ttk, filedialog
# APP_NAME — назва програми, яка показується в інтерфейсі.
APP_NAME = "Джарвіс"
# APP_VERSION — номер версії програми.
APP_VERSION = "3.6-UA-Screen-Mouse-Learning"
# BASE_DIR — папка, де знаходиться основний файл програми.
BASE_DIR = Path(__file__).resolve().parent
# CONFIG_PATH — шлях до файлу з командами та налаштуваннями.
CONFIG_PATH = BASE_DIR / "commands_uk.json"
# LEARNED_PATH — файл, де зберігаються вивчені користувачем команди.
LEARNED_PATH = BASE_DIR / "learned_commands.json"
# HISTORY_PATH — файл журналу історії команд.
HISTORY_PATH = BASE_DIR / "command_history.jsonl"
# SCREENSHOT_PATH — шлях для збереження знімка екрана.
SCREENSHOT_PATH = BASE_DIR / "screen.png"
# GAME_PATHS_PATH — файл зі збереженими шляхами до програм та ігор.
GAME_PATHS_PATH = BASE_DIR / "game_paths.json"
# DEFAULT_FOLDER — папка, яку Джарвіс створює на робочому столі.
DEFAULT_FOLDER = Path.home() / "Desktop" / "Jarvis"

# Кольори інтерфейсу програми.
BG = "#070b1a"
PANEL = "#0d1328"
CARD = "#121a33"
CARD2 = "#17213f"
ACCENT = "#38bdf8"
ACCENT2 = "#6366f1"
TEXT = "#e5eefc"
MUTED = "#8ea4c8"
GREEN = "#22c55e"
RED = "#ef4444"
YELLOW = "#facc15"
# DEFAULT_CONFIG — стандартні налаштування програми і список команд.
DEFAULT_CONFIG = {
    "assistant_name": "джарвіс",
    "confidence_threshold": 0.58,
    "speech_language": "uk-UA",
    "voice_timeout_seconds": 5,
    "phrase_time_limit_seconds": 8,
    "ollama_base_url": "http://127.0.0.1:11434",
    "ollama_model": "gemma3:1b",
    "ollama_vision_model": "llava:7b",
    "ollama_timeout_seconds": 120,
    "preferred_browser": "Opera GX",
    "speak_enabled": True,
    "speak_ai_answers": False,
    "wake_word_required": False,
    "assistant_active": True,
    "auto_execute_voice": True,
    "auto_learning_enabled": True,
    "auto_context_seconds": 45,
    "tts_prefer_ukrainian": True,
    "tts_engine": "edge_tts",
    "edge_tts_voice": "uk-UA-OstapNeural",
    "game_scan_enabled": True,
    "commands": {
        # Сайти і браузер: відкриває Google, YouTube або браузер.
        "open_google": ["відкрий гугл", "запусти google", "google", "открой гугл", "гугл"],
        "open_youtube": ["відкрий ютуб", "запусти youtube", "youtube", "открой ютуб", "ютуб"],
        "open_browser": ["відкрий браузер", "запусти браузер", "браузер", "открой браузер"],
        "open_opera_gx": ["відкрий opera gx", "відкрий опера gx", "запусти опера gx", "опера gx", "открой оперу gx"],
        # Програми: запускає Steam, Discord, Telegram та інші програми.
        "open_steam": ["відкрий steam", "відкрий стім", "запусти стім", "открой стим", "стім", "steam"],
        "open_discord": ["відкрий discord", "відкрий діскорд", "запусти дискорд", "открой дискорд", "discord", "дискорд"],
        "open_spotify": ["відкрий spotify", "відкрий спотіфай", "запусти спотіфай", "открой спотифай", "spotify", "спотіфай", "спотифай"],
        "open_telegram": ["відкрий telegram", "відкрий телеграм", "запусти телеграм", "открой телеграм", "telegram"],
        "open_notepad": ["відкрий блокнот", "запусти блокнот", "нотатник", "блокнот", "открой блокнот"],
        "open_calculator": ["відкрий калькулятор", "запусти калькулятор", "калькулятор", "открой калькулятор"],
        # Системні дії: створює папку, перемикає вікна, змінює гучність.
        "create_folder": ["створи папку", "створити папку", "нова папка", "создай папку"],
        "alt_tab": ["перемкни вікно", "наступне вікно", "альт таб", "alt tab"],
        "volume_up": ["збільш гучність", "гучніше", "додай звук", "сделай громче"],
        "volume_down": ["зменш гучність", "тихіше", "зменши звук", "сделай тише"],
        # Миша: рух курсора, кліки та прокрутка.
        "mouse_left": ["миша вліво", "мишку вліво", "курсор вліво", "мышку влево"],
        "mouse_right": ["миша вправо", "мишку вправо", "курсор вправо", "мышку вправо"],
        "mouse_up": ["миша вгору", "мишку вверх", "курсор вверх", "мышку вверх"],
        "mouse_down": ["миша вниз", "мишку вниз", "курсор вниз", "мышку вниз"],
        "mouse_click": ["клік", "натисни мишкою", "клацни", "клик"],
        "scroll_down": ["прокрути вниз", "скрол вниз", "листай вниз"],
        "scroll_up": ["прокрути вгору", "скрол вверх", "листай вверх"],
        # Інформаційні команди: екран, час, дата, довідка, новини.
        "screen": ["що на екрані", "подивись на екран", "аналіз екрана", "що ти бачиш на екрані"],
        "time_now": ["котра година", "скільки часу", "який час"],
        "date_today": ["яка сьогодні дата", "сьогоднішня дата", "який сьогодні день"],
        "help": ["що ти вмієш", "довідка", "команди", "помощь"],
        "open_news": ["відкрий новини", "відкрий новости", "покажи новини", "покажи новости", "новини", "новости"],
        # AI-запити: пояснення й питання передаються до Ollama.
        "ai_help": ["поясни", "що таке", "розкажи", "запитай", "чому", "як зробити"],
        "exit": ["завершити роботу", "закрийся", "вийти"]
    }
}
# APP_ALIASES — альтернативні назви програм, які може сказати користувач.
APP_ALIASES = {
    "steam": ["steam", "стім", "стим"],
    "discord": ["discord", "діскорд", "дискорд"],
    "spotify": ["spotify", "спотіфай", "спотифай"],
    "telegram": ["telegram", "телеграм"],
    "opera gx": ["opera gx", "опера gx", "опера джі екс", "опера"],
    "chrome": ["chrome", "хром", "google chrome"],
    "edge": ["edge", "едж", "microsoft edge"],
    "firefox": ["firefox", "файрфокс"],
    "brave": ["brave", "брейв"],
    "notepad": ["notepad", "блокнот", "нотатник"],
    "calculator": ["calculator", "калькулятор"],
    "vscode": ["visual studio code", "vs code", "vscode", "код"],
    "epic games": ["epic games", "епік", "эпик"],
    "battle.net": ["battle net", "battle.net", "батлнет"],
    "minecraft": ["minecraft", "майнкрафт"],
    "roblox": ["roblox", "роблокс"],
    "fortnite": ["fortnite", "фортнайт"],
    "valorant": ["valorant", "валорант"],
    "league of legends": ["league of legends", "лол", "ліга легенд", "лига легенд"],
    "counter strike": ["counter strike", "counter-strike", "cs2", "кс", "контра"],
    "dota 2": ["dota 2", "дота", "дота 2"],
    "gta": ["gta", "гта", "grand theft auto"],
    "genshin impact": ["genshin impact", "геншин"],
    "world of tanks": ["world of tanks", "танки", "ворлд оф танкс"],
}

# APP_SEARCH_TERMS — пошукові фрази Google, якщо програма не знайдена на ПК.
APP_SEARCH_TERMS = {
    "steam": "Steam official download",
    "discord": "Discord official download",
    "spotify": "Spotify official download",
    "telegram": "Telegram Desktop official download",
    "opera gx": "Opera GX official download",
    "chrome": "Google Chrome official download",
    "firefox": "Firefox official download",
    "brave": "Brave browser official download",
    "vscode": "Visual Studio Code official download",
    "epic games": "Epic Games Launcher official download",
    "battle.net": "Battle.net official download",
    "minecraft": "Minecraft official launcher download",
    "roblox": "Roblox official download",
    "fortnite": "Fortnite official Epic Games",
    "valorant": "Valorant official download",
    "league of legends": "League of Legends official download",
    "counter strike": "Counter Strike 2 Steam",
    "dota 2": "Dota 2 Steam",
    "gta": "Grand Theft Auto official",
    "genshin impact": "Genshin Impact official download",
    "world of tanks": "World of Tanks official download",
}

# read_json() — читає JSON-файл і повертає дані або стандартне значення.
def read_json(path: Path, default):
    try:
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        pass
    return default

# write_json() — записує дані у JSON-файл у зручному форматі.
def write_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=4), encoding="utf-8")

@dataclass

# Клас CommandResult — зберігає результат виконання команди: успіх, текст відповіді та потребу озвучення.
class CommandResult:
    ok: bool
    message: str
    speak: bool = True

# Клас BrowserLauncher — шукає браузер і відкриває сайти.
class BrowserLauncher:
    BROWSERS = {
        "Opera GX": [
            r"%LOCALAPPDATA%\Programs\Opera GX\opera.exe",
            r"%PROGRAMFILES%\Opera GX\opera.exe",
            r"%PROGRAMFILES(X86)%\Opera GX\opera.exe",
        ],
        "Chrome": [
            r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe",
            r"%PROGRAMFILES(X86)%\Google\Chrome\Application\chrome.exe",
            r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe",
        ],
        "Edge": [
            r"%PROGRAMFILES(X86)%\Microsoft\Edge\Application\msedge.exe",
            r"%PROGRAMFILES%\Microsoft\Edge\Application\msedge.exe",
        ],
        "Firefox": [
            r"%PROGRAMFILES%\Mozilla Firefox\firefox.exe",
            r"%PROGRAMFILES(X86)%\Mozilla Firefox\firefox.exe",
        ],
        "Brave": [
            r"%PROGRAMFILES%\BraveSoftware\Brave-Browser\Application\brave.exe",
            r"%PROGRAMFILES(X86)%\BraveSoftware\Brave-Browser\Application\brave.exe",
            r"%LOCALAPPDATA%\BraveSoftware\Brave-Browser\Application\brave.exe",
        ],
    }

    @staticmethod

    # _expand() — розкриває змінні середовища у шляху до файлу.
    def _expand(path: str) -> Path:
        return Path(os.path.expandvars(path))

    @classmethod

    # find_exe() — шукає виконуваний файл програми або браузера.
    def find_exe(cls, browser_name: str) -> Optional[Path]:
        for candidate in cls.BROWSERS.get(browser_name, []):
            path = cls._expand(candidate)
            if path.exists():
                return path
        return None

    @classmethod

    # open_url() — відкриває сайт у вибраному браузері.
    def open_url(cls, url: str, preferred: str = "Opera GX") -> Tuple[bool, str]:
        order = [preferred, "Opera GX", "Chrome", "Edge", "Firefox", "Brave"]
        seen = set()
        for browser in order:
            if not browser or browser in seen:
                continue
            seen.add(browser)
            exe = cls.find_exe(browser)
            if exe:
                subprocess.Popen([str(exe), url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return True, browser
        webbrowser.open(url)
        return True, "браузері за замовчуванням"

# Клас AppLauncher — шукає та запускає програми, ігри, ярлики і Steam-ігри.
class AppLauncher:
    """Пошук і запуск програм на Windows."""

    COMMON = {
        "steam": [
            r"%PROGRAMFILES(X86)%\Steam\steam.exe",
            r"%PROGRAMFILES%\Steam\steam.exe",
        ],
        "discord": [
            r"%LOCALAPPDATA%\Discord\Update.exe",
            r"%LOCALAPPDATA%\Discord\app-*\Discord.exe",
        ],
        "spotify": [
            r"%APPDATA%\Spotify\Spotify.exe",
            r"%LOCALAPPDATA%\Microsoft\WindowsApps\Spotify.exe",
        ],
        "telegram": [
            r"%APPDATA%\Telegram Desktop\Telegram.exe",
            r"%LOCALAPPDATA%\Programs\Telegram Desktop\Telegram.exe",
        ],
        "vscode": [
            r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe",
            r"%PROGRAMFILES%\Microsoft VS Code\Code.exe",
        ],
        "epic games": [
            r"%PROGRAMFILES(X86)%\Epic Games\Launcher\Portal\Binaries\Win64\EpicGamesLauncher.exe",
            r"%PROGRAMFILES%\Epic Games\Launcher\Portal\Binaries\Win64\EpicGamesLauncher.exe",
        ],
        "battle.net": [
            r"%PROGRAMFILES(X86)%\Battle.net\Battle.net Launcher.exe",
            r"%PROGRAMFILES%\Battle.net\Battle.net Launcher.exe",
        ],
        "minecraft": [
            r"%PROGRAMFILES(X86)%\Minecraft Launcher\MinecraftLauncher.exe",
            r"%PROGRAMFILES%\Minecraft Launcher\MinecraftLauncher.exe",
            r"%LOCALAPPDATA%\Programs\Minecraft Launcher\MinecraftLauncher.exe",
        ],
        "roblox": [
            r"%LOCALAPPDATA%\Roblox\Versions\*\RobloxPlayerBeta.exe",
        ],
        "valorant": [
            r"%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs\Riot Games\VALORANT.lnk",
            r"%PROGRAMFILES%\Riot Games\Riot Client\RiotClientServices.exe",
        ],
        "fortnite": [
            r"%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs\Fortnite.lnk",
            r"%PROGRAMFILES%\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteLauncher.exe",
        ],
        "league of legends": [
            r"%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs\League of Legends.lnk",
            r"%PROGRAMFILES%\Riot Games\League of Legends\LeagueClient.exe",
        ],
        "genshin impact": [
            r"%PROGRAMFILES%\Genshin Impact\launcher.exe",
            r"%PROGRAMFILES(X86)%\Genshin Impact\launcher.exe",
        ],
        "world of tanks": [
            r"%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs\Wargaming.net Game Center.lnk",
            r"%PROGRAMFILES(X86)%\Wargaming.net\GameCenter\wgc.exe",
        ],
        "opera gx": BrowserLauncher.BROWSERS["Opera GX"],
        "chrome": BrowserLauncher.BROWSERS["Chrome"],
        "edge": BrowserLauncher.BROWSERS["Edge"],
        "firefox": BrowserLauncher.BROWSERS["Firefox"],
        "brave": BrowserLauncher.BROWSERS["Brave"],
    }

    @staticmethod

    # _glob_expand() — знаходить файли за шаблоном шляху.
    def _glob_expand(pattern: str) -> List[Path]:
        # import glob — підключає модуль glob для роботи програми.
        import glob
        pattern = os.path.expandvars(pattern)
        return [Path(p) for p in glob.glob(pattern) if Path(p).exists()]

    @classmethod

    # normalize_app_name() — перетворює сказану назву програми у стандартну внутрішню назву.
    def normalize_app_name(cls, text: str) -> Optional[str]:
        t = text.lower()
        best = None
        best_score = 0.0
        for app, aliases in APP_ALIASES.items():
            for a in aliases:
                if a in t:
                    return app
                score = SequenceMatcher(None, t, a).ratio()
                if score > best_score:
                    best, best_score = app, score
        if best_score >= 0.72:
            return best
        return None

    @classmethod

    # find_exe() — шукає виконуваний файл програми або браузера.
    def find_exe(cls, app_name: str) -> Optional[Path]:
        app_name = app_name.lower().strip()
        if app_name in ["notepad", "calculator"]:
            return None
        for pattern in cls.COMMON.get(app_name, []):
            found = cls._glob_expand(pattern)
            if found:
                return found[-1]

        if platform.system().lower() == "windows":
            start_dirs = cls.start_menu_dirs()
            aliases = APP_ALIASES.get(app_name, [app_name])
            for base in start_dirs:
                if not base.exists():
                    continue
                for shortcut in base.rglob("*.lnk"):
                    name = shortcut.stem.lower()
                    if any(a in name for a in aliases):
                        return shortcut
        return None

    @classmethod

    # start_menu_dirs() — повертає папки меню Пуск і робочого столу для пошуку ярликів.
    def start_menu_dirs(cls) -> List[Path]:
        if platform.system().lower() != "windows":
            return []
        return [
            Path(os.environ.get("APPDATA", "")) / r"Microsoft\Windows\Start Menu\Programs",
            Path(os.environ.get("PROGRAMDATA", "")) / r"Microsoft\Windows\Start Menu\Programs",
            Path.home() / "Desktop",
            Path(os.environ.get("PUBLIC", r"C:\Users\Public")) / "Desktop",
        ]

    @classmethod

    # _score_name() — оцінює схожість сказаної назви з реальною назвою програми.
    def _score_name(cls, query: str, name: str) -> float:
        q = cls._simple(query)
        n = cls._simple(name)
        if not q or not n:
            return 0.0
        if q == n:
            return 1.0
        if q in n or n in q:
            return 0.92
        q_words = set(q.split())
        n_words = set(n.split())
        overlap = len(q_words & n_words) / max(1, len(q_words | n_words))
        return max(SequenceMatcher(None, q, n).ratio(), overlap)

    @staticmethod

    # _simple() — спрощує текст для кращого порівняння назв.
    def _simple(text: str) -> str:
        text = text.lower().replace("ё", "е")
        for a, b in {
            "стім": "steam", "стим": "steam", "майнкрафт": "minecraft", "роблокс": "roblox",
            "фортнайт": "fortnite", "валорант": "valorant", "дота": "dota 2", "гта": "gta",
            "танки": "world of tanks", "кс": "counter strike", "контра": "counter strike",
        }.items():
            text = text.replace(a, b)
        text = re.sub(r"[^а-яіїєa-z0-9\s]", " ", text, flags=re.IGNORECASE)
        return re.sub(r"\s+", " ", text).strip()

    @classmethod

    # find_shortcut_by_query() — шукає ярлик програми або гри за назвою.
    def find_shortcut_by_query(cls, query: str) -> Optional[Path]:
        """Шукає встановлену програму або гру за назвою у меню Пуск/на робочому столі."""
        q = cls._simple(query)
        if not q:
            return None
        best_path = None
        best_score = 0.0
        for base in cls.start_menu_dirs():
            if not base.exists():
                continue
            for ext in ("*.lnk", "*.url", "*.exe"):
                try:
                    iterator = base.rglob(ext)
                except Exception:
                    continue
                for item in iterator:
                    name = item.stem
                    score = cls._score_name(q, name)
                    if score >= 0.90:
                        return item
                    if score > best_score:
                        best_path, best_score = item, score
        return best_path if best_score >= 0.58 else None

    @classmethod

    # steam_library_dirs() — шукає бібліотеки Steam на різних дисках.
    def steam_library_dirs(cls) -> List[Path]:
        """Знаходить бібліотеки Steam, включно з дисками D/E, якщо вони записані у libraryfolders.vdf."""
        dirs: List[Path] = []
        candidates = [
            Path(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")) / "Steam",
            Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Steam",
        ]
        for root in candidates:
            if (root / "steamapps").exists():
                dirs.append(root)
            vdf = root / "steamapps" / "libraryfolders.vdf"
            if vdf.exists():
                try:
                    txt = vdf.read_text(encoding="utf-8", errors="ignore")
                    for m in re.finditer(r'"path"\s+"([^\"]+)"', txt):
                        path = Path(m.group(1).replace('\\\\', '\\'))
                        if path.exists():
                            dirs.append(path)

                    for m in re.finditer(r'"\d+"\s+"([A-Za-z]:[^\"]+)"', txt):
                        path = Path(m.group(1).replace('\\\\', '\\'))
                        if path.exists():
                            dirs.append(path)
                except Exception:
                    pass

        for drive in "CDEFGH":
            for tail in ["SteamLibrary", r"Games\SteamLibrary", r"Steam\steamapps"]:
                path = Path(f"{drive}:\\") / tail
                if path.exists():
                    dirs.append(path if path.name != "steamapps" else path.parent)
        unique: List[Path] = []
        seen = set()
        for d in dirs:
            key = str(d).lower()
            if key not in seen:
                seen.add(key)
                unique.append(d)
        return unique

    @classmethod

    # find_steam_game_uri() — знаходить Steam-гру і формує посилання для запуску.
    def find_steam_game_uri(cls, query: str) -> Optional[Tuple[str, str]]:
        """Повертає (steam://rungameid/ID, назва), якщо гра встановлена у Steam."""
        q = cls._simple(query)
        best = None
        best_score = 0.0
        for lib in cls.steam_library_dirs():
            steamapps = lib / "steamapps"
            if not steamapps.exists():
                continue
            for manifest in steamapps.glob("appmanifest_*.acf"):
                try:
                    txt = manifest.read_text(encoding="utf-8", errors="ignore")
                    appid_m = re.search(r'"appid"\s+"(\d+)"', txt)
                    name_m = re.search(r'"name"\s+"([^\"]+)"', txt)
                    installdir_m = re.search(r'"installdir"\s+"([^\"]+)"', txt)
                    if not appid_m:
                        continue
                    name = name_m.group(1) if name_m else manifest.stem
                    aliases = [name]
                    if installdir_m:
                        aliases.append(installdir_m.group(1))
                    score = max(cls._score_name(q, a) for a in aliases)
                    if score > best_score:
                        best_score = score
                        best = (f"steam://rungameid/{appid_m.group(1)}", name)
                except Exception:
                    continue
        return best if best and best_score >= 0.50 else None

    @classmethod

    # common_scan_roots() — повертає типові папки, де можуть бути програми та ігри.
    def common_scan_roots(cls) -> List[Path]:
        roots = []
        envs = ["PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA", "APPDATA"]
        for e in envs:
            val = os.environ.get(e)
            if val:
                roots.append(Path(val))
        for drive in "CDEFGH":
            for tail in ["Games", "Program Files", "Program Files (x86)", "Epic Games", "Riot Games", "XboxGames"]:
                p = Path(f"{drive}:\\") / tail
                if p.exists():
                    roots.append(p)
        return list(dict.fromkeys(roots))

    @classmethod

    # find_installed_exe_by_query() — шукає .exe-файл програми або гри у типових папках.
    def find_installed_exe_by_query(cls, query: str, max_seconds: float = 7.0) -> Optional[Path]:
        """Шукає exe у типових папках. Це допомагає, коли у гри немає ярлика в меню Пуск."""
        q = cls._simple(query)
        if not q:
            return None
        ignore = ["unins", "uninstall", "setup", "install", "update", "crash", "report", "helper", "service", "redist", "launcherhelper"]
        best_path = None
        best_score = 0.0
        start = time.time()
        for root in cls.common_scan_roots():
            if time.time() - start > max_seconds:
                break
            if not root.exists():
                continue
            try:
                for dirpath, dirnames, filenames in os.walk(root):
                    if time.time() - start > max_seconds:
                        break

                    low_dir = dirpath.lower()
                    if any(x in low_dir for x in ["\\windows\\", "\\temp", "\\cache", "\\node_modules", "\\python", "\\drivers"]):
                        dirnames[:] = []
                        continue

                    for fn in filenames:
                        if not fn.lower().endswith(".exe"):
                            continue
                        low = fn.lower()
                        if any(x in low for x in ignore):
                            continue
                        path = Path(dirpath) / fn
                        candidate = " ".join([path.stem, path.parent.name, path.parent.parent.name if path.parent.parent else ""])
                        score = cls._score_name(q, candidate)
                        if score >= 0.88:
                            return path
                        if score > best_score:
                            best_path, best_score = path, score
            except Exception:
                continue
        return best_path if best_score >= 0.62 else None

    @classmethod

    # find_game_target() — об’єднує пошук гри через ярлики, Steam, .exe та збережені шляхи.
    def find_game_target(cls, query: str) -> Optional[Tuple[str, str]]:
        """Шукає гру у 4 місцях: вивчені шляхи, ярлики, Steam-бібліотеки, exe у типових папках."""
        learned_paths = read_json(GAME_PATHS_PATH, {})
        q = cls._simple(query)
        for name, path in learned_paths.items():
            if cls._score_name(q, name) >= 0.72 and Path(path).exists():
                return (str(Path(path)), Path(path).stem)
        shortcut = cls.find_shortcut_by_query(query)
        if shortcut:
            return (str(shortcut), shortcut.stem)
        steam = cls.find_steam_game_uri(query)
        if steam:
            return steam
        exe = cls.find_installed_exe_by_query(query)
        if exe:
            try:
                learned_paths[query] = str(exe)
                write_json(GAME_PATHS_PATH, learned_paths)
            except Exception:
                pass
            return (str(exe), exe.stem)
        return None

    @classmethod

    # list_installed_games_and_apps() — формує список знайдених програм та ігор.
    def list_installed_games_and_apps(cls, limit: int = 80) -> List[str]:
        names = []
        seen = set()
        ignore = ["uninstall", "readme", "documentation", "help", "update", "setup"]

        # add() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def add(name: str):
            name = name.strip()
            low = name.lower()
            if not name or any(x in low for x in ignore) or low in seen:
                return
            seen.add(low)
            names.append(name)

        for base in cls.start_menu_dirs():
            if not base.exists():
                continue
            for item in base.rglob("*.lnk"):
                add(item.stem)
                if len(names) >= limit:
                    return names

        for lib in cls.steam_library_dirs():
            steamapps = lib / "steamapps"
            if not steamapps.exists():
                continue
            for manifest in steamapps.glob("appmanifest_*.acf"):
                try:
                    txt = manifest.read_text(encoding="utf-8", errors="ignore")
                    m = re.search(r'"name"\s+"([^\"]+)"', txt)
                    if m:
                        add(m.group(1))
                        if len(names) >= limit:
                            return names
                except Exception:
                    pass

        for name in read_json(GAME_PATHS_PATH, {}).keys():
            add(name)
        return names[:limit]

    @classmethod

    # open_app() — відкриває програму або гру, а якщо не знаходить, запускає пошук Google.
    def open_app(cls, app_name: str, preferred_browser: str, log: Callable[[str], None]) -> CommandResult:
        app_name = app_name.lower().strip()
        try:
            if app_name == "notepad":
                subprocess.Popen(["notepad.exe"])
                return CommandResult(True, "Так, відкриваю блокнот.")
            if app_name == "calculator":
                subprocess.Popen(["calc.exe"])
                return CommandResult(True, "Так, відкриваю калькулятор.")
            exe = cls.find_exe(app_name)
            if exe:
                if app_name == "discord" and exe.name.lower() == "update.exe":
                    subprocess.Popen([str(exe), "--processStart", "Discord.exe"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    os.startfile(str(exe)) if platform.system().lower() == "windows" else subprocess.Popen([str(exe)])
                nice = app_name.upper() if app_name in ["vscode"] else app_name.title()
                return CommandResult(True, f"Так, відкриваю {nice}.")
            target = cls.find_game_target(app_name)
            if target:
                target_path, display_name = target
                if target_path.startswith("steam://"):
                    os.startfile(target_path) if platform.system().lower() == "windows" else webbrowser.open(target_path)
                else:
                    os.startfile(target_path) if platform.system().lower() == "windows" else subprocess.Popen([target_path])
                return CommandResult(True, f"Так, відкриваю {display_name}.")
            search = APP_SEARCH_TERMS.get(app_name, app_name)
            url = "https://www.google.com/search?q=" + urllib.parse.quote(search)
            _, browser = BrowserLauncher.open_url(url, preferred_browser)
            return CommandResult(False, f"{app_name.title()} не знайдено на комп'ютері. Відкриваю пошук Google у {browser}.")
        except Exception as e:
            log(f"Помилка запуску {app_name}: {e}")
            url = "https://www.google.com/search?q=" + urllib.parse.quote(APP_SEARCH_TERMS.get(app_name, app_name))
            BrowserLauncher.open_url(url, preferred_browser)
            return CommandResult(False, f"Не вдалося запустити {app_name}. Відкриваю пошук Google.")

# Клас OllamaAssistant — відповідає за зв’язок із локальною AI-моделлю Ollama.
class OllamaAssistant:

    # __init__() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def __init__(self, config: Dict, log_callback: Callable[[str], None]):
        self.config = config
        self.log = log_callback

    @property

    # base_url() — повертає адресу локального сервера Ollama.
    def base_url(self) -> str:
        return str(self.config.get("ollama_base_url", "http://127.0.0.1:11434")).rstrip("/")

    @property

    # model() — повертає назву основної AI-моделі.
    def model(self) -> str:
        return str(self.config.get("ollama_model", "gemma3:1b")).strip() or "gemma3:1b"

    @property

    # screen_model() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def screen_model(self) -> str:
        return str(self.config.get("ollama_vision_model", "llava:7b")).strip() or "llava:7b"

    @property

    # timeout() — повертає час очікування відповіді від Ollama.
    def timeout(self) -> int:
        try:
            return int(self.config.get("ollama_timeout_seconds", 120))
        except Exception:
            return 120

    # _request_json() — надсилає HTTP-запит до Ollama і повертає JSON-відповідь.
    def _request_json(self, endpoint: str, payload: Optional[dict] = None, method: str = "GET") -> dict:
        url = self.base_url + endpoint
        data = None
        headers = {"Content-Type": "application/json"}
        if payload is not None:
            data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            method = "POST"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        return json.loads(raw) if raw.strip() else {}

    # installed_models() — отримує список встановлених моделей Ollama.
    def installed_models(self) -> List[str]:
        data = self._request_json("/api/tags")
        return [str(x.get("name")) for x in data.get("models", []) if x.get("name")]

    # choose_model() — вибирає потрібну модель Ollama або найближчу доступну.
    def choose_model(self, screen: bool = False) -> str:
        models = self.installed_models()
        wanted = self.screen_model if screen else self.model
        if wanted in models:
            return wanted
        base = wanted.split(":")[0]
        for m in models:
            if m.split(":")[0] == base:
                return m
        if screen:
            raise RuntimeError("Для цієї дії використовується збереження скріншота")
        if models:
            self.config["ollama_model"] = models[0]
            return models[0]
        raise RuntimeError("Ollama працює, але моделей немає. Виконайте: ollama pull gemma3:1b")

    # check_status() — перевіряє, чи працює Ollama і які моделі доступні.
    def check_status(self) -> str:
        try:
            models = self.installed_models()
            if not models:
                return "Ollama знайдено, але моделей немає. Виконайте: ollama pull gemma3:1b"
            model = self.choose_model(False)
            return "Ollama працює. Активна модель: " + model + ". Доступні: " + ", ".join(models)
        except Exception as e:
            return f"Ollama не відповідає або не налаштована: {e}"

    # ask() — надсилає питання користувача до AI-моделі.
    def ask(self, prompt: str) -> str:
        prompt = prompt.strip()
        if not prompt:
            return "Напишіть або скажіть питання для AI."
        model = self.choose_model(False)
        system_prompt = (
            "Ти Джарвіс — український локальний AI-асистент для керування комп'ютером. "
            "Відповідай ТІЛЬКИ українською мовою, якщо користувач прямо не просить іншу мову. "
            "Не починай відповідь англійськими словами. Не використовуй англійські вставки, Sure, Okay, As an AI, I can. "
            "Відповідай коротко, чітко і як живий помічник. "
            "Якщо користувач питає навчальне питання — поясни нормально, простими словами. "
            "Якщо користувач просить відкрити програму або сайт — відповідай коротко українською: 'Так, відкриваю ...'. "
            "Якщо питання потребує актуальних даних, наприклад погода, курс валют або новини, не вигадуй значення, а скажи, що краще виконати пошук у Google."
        )
        payload = {
            "model": model,
            "prompt": system_prompt + "\n\nЗапит користувача: " + prompt,
            "stream": False,
            "options": {"temperature": 0.2, "num_predict": 300},
        }
        data = self._request_json("/api/generate", payload=payload)
        return str(data.get("response", "")).strip() or "Ollama не повернула текст відповіді."

    # classify() — просить Ollama визначити намір незрозумілої команди.
    def classify(self, text: str) -> dict:
        """Допоміжна класифікація, якщо звичайний парсер не впорався.
        Важливо: AI не додає нові команди, а тільки вибирає один із готових намірів.
        """
        try:
            model = self.choose_model(False)
            prompt = (
                "Ти класифікатор команд для голосового асистента. "
                "Відповідай тільки JSON без пояснень. "
                "Можливі intent: open_app, open_site, google_search, youtube_search, type_text, mouse_move, unknown. "
                "Поля: intent, target, query, direction, text. "
                "Правила: "
                "1) open_app використовуй тільки якщо користувач явно просить відкрити/запустити програму, гру або сайт: 'відкрий', 'запусти', 'открой', 'open'. "
                "2) Якщо фраза схожа на запит інформації або пошук, став google_search. Наприклад: курс долара, курс євро, погода, новини, ціна, купити, мишка Bloody, клавіатура Real, назва товару або просто незрозуміла назва. "
                "3) mouse_move використовуй тільки коли є дія з курсором: мишку вправо, курсор вниз, клік, подвійний клік, прокрути вниз. Якщо 'мишка' — це назва товару, став google_search. "
                "4) youtube_search використовуй тільки для пошуку відео або фрази 'знайди на YouTube'. "
                "5) type_text використовуй тільки для явних команд 'введи текст', 'надрукуй текст', 'впиши текст'. "
                "6) Не відкривай калькулятор для фраз 'курс долара', 'курс валют', 'ціна', 'погода'. Для них завжди google_search. "
                "Команда користувача: " + text
            )
            payload = {"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.0, "num_predict": 160}}
            raw = str(self._request_json("/api/generate", payload=payload).get("response", ""))
            m = re.search(r"\{.*\}", raw, flags=re.S)
            if m:
                return json.loads(m.group(0))
        except Exception as e:
            self.log(f"AI-класифікація не спрацювала: {e}")
        return {"intent": "unknown"}

    # analyze_screen() — передає скріншот у модель для опису екрана.
    def analyze_screen(self, image_path: Path) -> str:
        model = self.choose_model(True)
        img64 = base64.b64encode(image_path.read_bytes()).decode("ascii")
        prompt = "Опиши українською, що видно на екрані. Коротко і практично."
        payload = {"model": model, "prompt": prompt, "images": [img64], "stream": False, "options": {"temperature": 0.1, "num_predict": 250}}
        data = self._request_json("/api/generate", payload=payload)
        return str(data.get("response", "")).strip() or "Не вдалося отримати опис екрана."

# Клас JarvisEngine — головне ядро, яке розпізнає команди та запускає потрібні дії.
class JarvisEngine:

    # __init__() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def __init__(self, log_callback: Callable[[str], None], status_callback: Callable[[str], None]):
        self.log = log_callback
        self.set_status = status_callback
        self.config = self.load_config()
        self.learned = read_json(LEARNED_PATH, {"aliases": {}})
        self.system = platform.system().lower()
        self.ai = OllamaAssistant(self.config, self.log)
        self.input_mode = None
        self.input_expires = 0.0

    # load_config() — завантажує конфігурацію або створює стандартну.
    def load_config(self) -> Dict:
        if not CONFIG_PATH.exists():
            write_json(CONFIG_PATH, DEFAULT_CONFIG)
            return json.loads(json.dumps(DEFAULT_CONFIG, ensure_ascii=False))
        config = read_json(CONFIG_PATH, {})
        for key, value in DEFAULT_CONFIG.items():
            config.setdefault(key, value)
        config.setdefault("commands", {})
        for key, value in DEFAULT_CONFIG["commands"].items():
            config["commands"].setdefault(key, value)
        return config

    # save_config() — зберігає налаштування і вивчені команди.
    def save_config(self) -> None:
        write_json(CONFIG_PATH, self.config)
        write_json(LEARNED_PATH, self.learned)

    # remember_history() — записує команду та результат у журнал історії.
    def remember_history(self, raw: str, result: CommandResult) -> None:
        try:
            with HISTORY_PATH.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"time": time.time(), "command": raw, "result": result.message, "ok": result.ok}, ensure_ascii=False) + "\n")
        except Exception:
            pass

        if result.ok and self.config.get("auto_learning_enabled", True):
            try:
                norm = self.normalize(raw)
                if norm and len(norm) <= 80:
                    self.learned.setdefault("successful_phrases", {})[norm] = {
                        "last_result": result.message,
                        "time": time.time()
                    }
                    write_json(LEARNED_PATH, self.learned)
            except Exception:
                pass

    # normalize() — очищує текст команди і приводить його до зручного вигляду.
    def normalize(self, text: str) -> str:
        text = text.lower().strip()
        assistant_name = self.config.get("assistant_name", "джарвіс").lower()
        text = re.sub(rf"\b{re.escape(assistant_name)}\b", "", text).strip()
        replacements = {
            "открой": "відкрий", "запусти": "запусти", "найди": "знайди", "поищи": "знайди",
            "ютюб": "ютуб", "ютаб": "ютуб", "дискорд": "discord", "діскорд": "discord",
            "стим": "steam", "стім": "steam", "спотифай": "spotify", "спотіфай": "spotify",
            "гугл": "google", "хром": "chrome", "оперу": "opera", "мышку": "мишку", "мышка": "миша", "мышь": "миша", "мишьку": "мишку",
            "в право": "вправо", "в лево": "вліво", "в низ": "вниз", "в верх": "вгору",
            "новости": "новини", "новость": "новини", "новостi": "новини",
            "майнкрафт": "minecraft", "роблокс": "roblox", "фортнайт": "fortnite", "валорант": "valorant", "дота": "dota 2", "танки": "world of tanks",
        }
        for a, b in replacements.items():
            text = text.replace(a, b)
        text = text.replace("ґ", "г")
        text = re.sub(r"[^а-яіїєёa-z0-9\s\.\-:/]", " ", text, flags=re.IGNORECASE)
        return re.sub(r"\s+", " ", text).strip()

    # speak() — озвучує відповідь через edge-tts або резервний системний голос.
    def speak(self, text: str, force: bool = False) -> None:
        """Озвучка коротких відповідей українською.
        Спочатку пробуємо edge-tts з українським голосом Microsoft. Якщо пакета немає
        або немає інтернету, використовуємо pyttsx3 і системні голоси Windows.
        """
        self.log(f"Джарвіс: {text}")
        if not self.config.get("speak_enabled", True):
            return
        clean_text = str(text).replace("\n", " ").strip()[:450]
        if not clean_text:
            return
        engine = str(self.config.get("tts_engine", "edge_tts")).lower()
        if engine == "edge_tts":
            try:
                # import asyncio — підключає модуль asyncio для роботи програми.
                import asyncio
                # import tempfile — підключає модуль tempfile для роботи програми.
                import tempfile
                # import edge_tts — підключає модуль edge_tts для роботи програми.
                import edge_tts
                voice = str(self.config.get("edge_tts_voice", "uk-UA-OstapNeural"))
                out = Path(tempfile.gettempdir()) / f"jarvis_ua_voice_{int(time.time()*1000)}.mp3"

                async def _make_voice():
                    communicate = edge_tts.Communicate(clean_text, voice)
                    await communicate.save(str(out))

                asyncio.run(_make_voice())
                if platform.system().lower() == "windows":
                    ms = max(1800, min(12000, len(clean_text.split()) * 520))
                    ps = (
                        "Add-Type -AssemblyName presentationCore; "
                        f"$p=New-Object System.Windows.Media.MediaPlayer; $p.Open([Uri]'{out.as_uri()}'); "
                        f"$p.Play(); Start-Sleep -Milliseconds {ms}; $p.Close()"
                    )
                    subprocess.Popen(["powershell", "-NoProfile", "-Command", ps], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    return
                else:
                    subprocess.Popen(["xdg-open", str(out)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    return
            except Exception as e:
                self.log(f"Українська онлайн-озвучка edge-tts недоступна, пробую системний голос Windows. Деталі: {e}")
        try:
            # import pyttsx3 — підключає модуль pyttsx3 для роботи програми.
            import pyttsx3
            tts = pyttsx3.init()
            voices = tts.getProperty("voices") or []
            preferred = None
            fallback = None
            for v in voices:
                name = (getattr(v, "name", "") + " " + getattr(v, "id", "") + " " + str(getattr(v, "languages", ""))).lower()
                if any(x in name for x in ["ukrain", "uk_", "uk-", "укра", "ukrainian"]):
                    preferred = v
                    break
                if fallback is None and any(x in name for x in ["russian", "ru_", "ru-", "polish", "pl_", "pl-"]):
                    fallback = v
            if preferred is not None:
                tts.setProperty("voice", preferred.id)
            elif fallback is not None:
                tts.setProperty("voice", fallback.id)
            else:
                self.log("Український голос Windows не знайдено. Для кращої озвучки встановіть пакет edge-tts або український голос Windows.")
            tts.setProperty("rate", 165)
            tts.say(clean_text)
            tts.runAndWait()
        except Exception as e:
            self.log(f"Озвучка недоступна: {e}")

    # set_input_mode() — запам’ятовує режим контекстного пошуку Google або YouTube.
    def set_input_mode(self, mode: Optional[str]) -> None:
        self.input_mode = mode
        try:
            sec = int(self.config.get("auto_context_seconds", 45))
        except Exception:
            sec = 45
        self.input_expires = time.time() + max(10, sec)

    # is_command_like() — перевіряє, чи текст схожий на команду, а не на пошуковий запит.
    def is_command_like(self, text: str) -> bool:
        command_words = [
            "відкрий", "запусти", "знайди", "пошук", "клік", "клик", "миша", "мишку", "курсор", "вправо", "вліво", "вниз", "вгору", "вверх",
            "скрол", "прокрути", "введи текст", "надрукуй текст", "впиши текст", "спи", "слухай",
            "поясни", "що таке", "розкажи", "котра година", "яка дата", "завершити"
        ]
        return any(w in text for w in command_words)

    # continue_context_input() — після відкриття Google або YouTube сприймає звичайну фразу як пошуковий запит.
    def continue_context_input(self, text: str) -> Optional[CommandResult]:
        """Після відкриття Google/YouTube користувач може просто сказати запит,
        і Джарвіс сам введе його як пошук без кнопок.
        """
        if not self.input_mode or time.time() > self.input_expires:
            self.input_mode = None
            return None
        query = text.strip()
        if not query or self.is_command_like(query):
            return None
        if self.input_mode == "youtube_search":
            url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
            BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
            self.set_input_mode("youtube_search")
            return CommandResult(True, f"Так, шукаю на YouTube: {query}.")
        if self.input_mode == "google_search":
            url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
            BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
            self.set_input_mode("google_search")
            return CommandResult(True, f"Так, шукаю в Google: {query}.")
        return None

    # match_command() — порівнює текст із командами та шукає найбільш схожий варіант.
    def match_command(self, text: str) -> Tuple[Optional[str], float, str]:
        normalized = self.normalize(text)
        best_key, best_score, best_phrase = None, 0.0, ""

        for phrase, action in self.learned.get("aliases", {}).items():
            p = self.normalize(phrase)
            if p and p in normalized:
                return action, 1.0, phrase
        for key, phrases in self.config.get("commands", {}).items():
            for phrase in phrases:
                phrase_norm = self.normalize(phrase)
                if phrase_norm and phrase_norm in normalized:
                    return key, 1.0, phrase
                score = SequenceMatcher(None, normalized, phrase_norm).ratio()
                if score > best_score:
                    best_key, best_score, best_phrase = key, score, phrase
        threshold = float(self.config.get("confidence_threshold", 0.58))
        if best_score >= threshold:
            return best_key, best_score, best_phrase
        return None, best_score, best_phrase

    # execute() — головна функція виконання текстової команди.
    def execute(self, raw_text: str) -> CommandResult:
        text = self.normalize(raw_text)
        if not text:
            return CommandResult(False, "Команда порожня або не розпізнана.")

        result = self._execute_inner(raw_text, text)
        self.remember_history(raw_text, result)
        return result

    # process_voice_text() — обробляє голосову команду з урахуванням імені Джарвіс.
    def process_voice_text(self, raw_text: str) -> Optional[CommandResult]:
        """Обробка голосу в стилі Джарвіса: реагує тільки на ім'я, уміє засинати і прокидатися."""
        original = raw_text.strip()
        text = self.normalize(original)
        if not text:
            return None

        name = str(self.config.get("assistant_name", "джарвіс")).lower()
        wake_required = bool(self.config.get("wake_word_required", True))
        has_name = name in original.lower() or name in text or "jarvis" in original.lower() or "джервис" in text

        sleep_words = ["спи", "засни", "режим очікування", "не слухай", "відключись", "вимкнись", "стоп слухати", "усни", "спать", "выключись", "не слушай", "перестань слушать"]
        wake_words = ["прокинься", "слухай", "увімкнись", "включись", "активуйся", "починай", "проснись", "слушай", "включайся", "активируйся"]

        if has_name and any(w in text for w in sleep_words):
            self.config["assistant_active"] = False
            self.save_config()
            return CommandResult(True, "Добре, переходжу в режим очікування. Щоб увімкнути мене, скажіть: Джарвіс, слухай.")

        if has_name and any(w in text for w in wake_words):
            self.config["assistant_active"] = True
            self.save_config()
            return CommandResult(True, "Я слухаю. Скажіть команду після слова Джарвіс.")

        if not self.config.get("assistant_active", True):
            if has_name:
                return CommandResult(True, "Я в режимі очікування. Скажіть: Джарвіс, слухай.")
            self.log(f"Почув: {original} — ігнорую, бо Джарвіс вимкнений.")
            return None

        if wake_required and not has_name:
            self.log(f"Почув: {original} — чекаю звернення 'Джарвіс'.")
            return None

        cleaned = re.sub(r"\b(джарвіс|джервис|jarvis)\b", "", original, flags=re.IGNORECASE).strip()
        if not cleaned:
            return CommandResult(True, "Так, я слухаю.")
        return self.execute(cleaned)

    # _execute_inner() — послідовно перевіряє типи команд і запускає потрібну дію.
    def _execute_inner(self, raw_text: str, text: str) -> CommandResult:

        learned = self.try_learn_alias(text)
        if learned:
            return learned

        mouse = self.try_mouse(text)
        if mouse:
            return mouse

        app = self.try_open_app(text)
        if app:
            return app

        type_res = self.try_type_text(raw_text, text)
        if type_res:
            return type_res

        search = self.try_search_commands(text)
        if search:
            return search

        context_result = self.continue_context_input(text)
        if context_result:
            return context_result

        command, score, phrase = self.match_command(text)
        self.log(f"Розпізнано: '{raw_text}' | команда: {command or 'невідомо'} | збіг: {score:.2f}")

        actions = {
            "open_google": lambda: self.open_url("https://www.google.com", "Відкриваю Google."),
            "open_youtube": lambda: self.open_url("https://www.youtube.com", "Відкриваю YouTube."),
            "open_browser": lambda: self.open_url("https://www.google.com", "Відкриваю браузер."),
            "open_opera_gx": lambda: AppLauncher.open_app("opera gx", self.config.get("preferred_browser", "Opera GX"), self.log),
            "open_steam": lambda: AppLauncher.open_app("steam", self.config.get("preferred_browser", "Opera GX"), self.log),
            "open_discord": lambda: AppLauncher.open_app("discord", self.config.get("preferred_browser", "Opera GX"), self.log),
            "open_spotify": lambda: AppLauncher.open_app("spotify", self.config.get("preferred_browser", "Opera GX"), self.log),
            "open_telegram": lambda: AppLauncher.open_app("telegram", self.config.get("preferred_browser", "Opera GX"), self.log),
            "open_notepad": lambda: AppLauncher.open_app("notepad", self.config.get("preferred_browser", "Opera GX"), self.log),
            "open_calculator": lambda: AppLauncher.open_app("calculator", self.config.get("preferred_browser", "Opera GX"), self.log),
            "create_folder": self.create_folder,
            "alt_tab": self.alt_tab,
            "volume_up": lambda: self.volume("up"),
            "volume_down": lambda: self.volume("down"),
            "time_now": self.time_now,
            "date_today": self.date_today,
            "screen": self.screen_analyze,
            "help": self.help_text,
            "open_news": lambda: self.try_search_commands("відкрий новини") or CommandResult(True, "Відкриваю новини."),
            "ai_help": lambda: self.ask_ai(text),
            "exit": lambda: CommandResult(True, "Завершую роботу Джарвіса."),
        }
        if command in actions:
            return actions[command]()
        if command and command.startswith("open_custom:"):
            name = command.split(":", 1)[1]
            target = AppLauncher.find_game_target(name)
            if target:
                target_path, display_name = target
                if target_path.startswith("steam://"):
                    os.startfile(target_path) if platform.system().lower() == "windows" else webbrowser.open(target_path)
                else:
                    os.startfile(target_path) if platform.system().lower() == "windows" else subprocess.Popen([target_path])
                return CommandResult(True, f"Так, відкриваю {display_name}.")

        classified = self.execute_ai_classification(text)
        if classified:
            return classified

        return self.ask_ai(text)

    # try_learn_alias() — навчає систему новому псевдоніму або шляху до гри.
    def try_learn_alias(self, text: str) -> Optional[CommandResult]:

        if any(x in text for x in ["навчи гру", "запамятай гру", "запам'ятай гру"]):
            m = re.search(r"(?:навчи гру|запамятай гру|запам'ятай гру)\s+(.+?)\s+шлях\s+(.+)$", text, flags=re.IGNORECASE)
            if not m:
                return CommandResult(False, "Щоб вручну додати гру, скажіть: 'навчи гру майнкрафт шлях C:\\Games\\Minecraft\\MinecraftLauncher.exe'.")
            name = m.group(1).strip()
            path_txt = m.group(2).strip().strip('"')
            path = Path(path_txt)
            if not path.exists():
                return CommandResult(False, f"Я не бачу такого файлу: {path_txt}. Скопіюйте точний шлях до .exe або ярлика.")
            learned_paths = read_json(GAME_PATHS_PATH, {})
            learned_paths[name] = str(path)
            write_json(GAME_PATHS_PATH, learned_paths)
            self.learned.setdefault("aliases", {})[name] = "open_custom:" + name
            self.save_config()
            return CommandResult(True, f"Запам'ятав гру '{name}'. Тепер можна сказати: відкрий {name}.")

        if not any(x in text for x in ["навчи команду", "запамятай", "запам'ятай"]):
            return None
        m = re.search(r"(?:навчи команду|запамятай|запам'ятай)\s+(.+?)\s+(?:як|це)\s+(.+)$", text)
        if not m:
            return CommandResult(False, "Щоб навчити команду, скажіть: 'навчи команду дс як discord'.")
        phrase = m.group(1).strip()
        target = m.group(2).strip()
        app = AppLauncher.normalize_app_name(target) or target
        self.learned.setdefault("aliases", {})[phrase] = "open_" + app.replace(" ", "_").replace(".", "_")
        if app not in APP_ALIASES:
            APP_ALIASES[app] = [app]
        self.save_config()
        return CommandResult(True, f"Запам'ятав: команда '{phrase}' буде відкривати {app}.")

    # try_search_commands() — обробляє пошук у Google, YouTube і відкриття сайтів.
    def try_search_commands(self, text: str) -> Optional[CommandResult]:

        if any(x in text for x in ["знайди на ютуб", "пошук на ютуб", "відео", "видео"]):
            query = text
            for pat in ["знайди на ютубі", "знайди на ютуб", "пошук на ютубі", "пошук на ютуб", "відео", "видео"]:
                query = query.replace(pat, " ")
            query = query.strip()
            if not query:
                query = "популярні відео"
            url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
            ok, browser = BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
            self.set_input_mode("youtube_search")
            return CommandResult(ok, f"Так, шукаю на YouTube: {query}.")

        if (text.startswith("знайди") or text.startswith("пошук") or
            any(x in text for x in ["погода", "курс валют", "новини", "новости"]) or
            any(x in text for x in ["відкрий новини", "відкрий новости", "покажи новини", "покажи новости"])):
            query = re.sub(r"^(знайди|пошук|знайди в google|знайди в гуглі|відкрий|покажи)", "", text).strip()
            if query in ["новини", "новости", ""]:
                query = "новини Україна сьогодні"
            if not query:
                query = text
            url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
            ok, browser = BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
            self.set_input_mode("google_search")
            return CommandResult(ok, f"Так, шукаю в Google: {query}.")

        if text.startswith("відкрий сайт") or text.startswith("відкрити сайт"):
            site = text.replace("відкрий сайт", "").replace("відкрити сайт", "").strip()
            if site and not site.startswith(("http://", "https://")):
                site = "https://" + site
            ok, browser = BrowserLauncher.open_url(site, self.config.get("preferred_browser", "Opera GX"))
            return CommandResult(ok, f"Так, відкриваю сайт: {site}.")
        return None

    # try_type_text() — вставляє продиктований текст в активне поле через буфер обміну.
    def try_type_text(self, raw: str, text: str) -> Optional[CommandResult]:
        """Введення тексту виконується тільки за явною командою.
        Звичайне 'напиши відповідь/текст/пояснення' більше НЕ друкується в активне поле,
        а йде в AI-відповідь.
        """
        explicit_triggers = [
            "введи текст", "введи в поле", "надрукуй текст", "надрукуй в поле",
            "впиши текст", "впиши в поле", "напечатай текст", "напечатай в поле"
        ]
        trigger = None
        for t in explicit_triggers:
            if text.startswith(t):
                trigger = t
                break
        if trigger is None:
            return None
        content = text[len(trigger):].strip()
        if not content:
            return CommandResult(False, "Скажіть текст, який потрібно ввести в активне поле.")
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            # import pyperclip — підключає модуль pyperclip для роботи програми.
            import pyperclip
            pyperclip.copy(content)
            pyautogui.hotkey("ctrl", "v")
            return CommandResult(True, f"Вводжу текст в активне поле: {content[:60]}.")
        except Exception as e:
            return CommandResult(False, f"Для введення тексту потрібні pyautogui і pyperclip. Деталі: {e}")

    # try_mouse() — керує мишею, кліками і прокруткою через PyAutoGUI.
    def try_mouse(self, text: str) -> Optional[CommandResult]:
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
        except Exception:
            if any(x in text for x in ["миша", "мишку", "курсор", "клік", "скрол"]):
                return CommandResult(False, "Для керування мишею потрібно встановити pyautogui.")
            return None
        amount = 140
        nums = re.findall(r"\d+", text)
        if nums:
            amount = min(1000, max(10, int(nums[0])))
        if any(x in text for x in ["вліво", "влево"]):
            pyautogui.moveRel(-amount, 0, duration=0.15)
            return CommandResult(True, "Рухаю мишку вліво.")
        if any(x in text for x in ["вправо"]):
            pyautogui.moveRel(amount, 0, duration=0.15)
            return CommandResult(True, "Рухаю мишку вправо.")
        if any(x in text for x in ["вгору", "вверх"]):
            pyautogui.moveRel(0, -amount, duration=0.15)
            return CommandResult(True, "Рухаю мишку вгору.")
        if any(x in text for x in ["вниз"]):
            pyautogui.moveRel(0, amount, duration=0.15)
            return CommandResult(True, "Рухаю мишку вниз.")
        if any(x in text for x in ["подвійний клік", "двойной клик"]):
            pyautogui.doubleClick()
            return CommandResult(True, "Виконую подвійний клік.")
        if any(x in text for x in ["клік", "клик", "клацни", "натисни мишкою"]):
            pyautogui.click()
            return CommandResult(True, "Натискаю мишкою.")
        if "скрол" in text or "прокрути" in text or "листай" in text:
            if any(x in text for x in ["вгору", "вверх"]):
                pyautogui.scroll(5)
                return CommandResult(True, "Прокручую вгору.")
            pyautogui.scroll(-5)
            return CommandResult(True, "Прокручую вниз.")
        return None

    # try_open_app() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def try_open_app(self, text: str) -> Optional[CommandResult]:
        if not any(x in text for x in ["відкрий", "запусти", "open", "открыть"]):
            return None
        app_text = re.sub(r"^(відкрий|запусти|open|открыть)\s+", "", text).strip()
        app = AppLauncher.normalize_app_name(app_text)
        if not app:

            target = AppLauncher.find_game_target(app_text)
            if target:
                target_path, display_name = target
                try:
                    if target_path.startswith("steam://"):
                        os.startfile(target_path) if platform.system().lower() == "windows" else webbrowser.open(target_path)
                    else:
                        os.startfile(target_path) if platform.system().lower() == "windows" else subprocess.Popen([target_path])
                        learned_paths = read_json(GAME_PATHS_PATH, {})
                        learned_paths[app_text] = target_path
                        write_json(GAME_PATHS_PATH, learned_paths)
                    self.learned.setdefault("aliases", {})[app_text] = "open_custom:" + app_text
                    self.save_config()
                    return CommandResult(True, f"Так, відкриваю {display_name}.")
                except Exception as e:
                    self.log(f"Не вдалося відкрити знайдену гру/програму {target_path}: {e}")

            url = "https://www.google.com/search?q=" + urllib.parse.quote(app_text + " official")
            BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
            return CommandResult(False, f"Я не знайшов '{app_text}' на комп'ютері. Відкриваю пошук Google. Щоб я точно запам'ятав гру, скажіть: навчи гру {app_text} шлях C:\\шлях\\Game.exe")

        self.learned.setdefault("aliases", {})[app_text] = "open_" + app.replace(" ", "_").replace(".", "_")
        self.save_config()
        return AppLauncher.open_app(app, self.config.get("preferred_browser", "Opera GX"), self.log)

    # execute_ai_classification() — виконує дію, яку Smart Understanding визначив через Ollama.
    def execute_ai_classification(self, text: str) -> Optional[CommandResult]:
        data = self.ai.classify(text)
        intent = str(data.get("intent", "unknown")).strip().lower()

        open_words = ["відкрий", "відкрити", "запусти", "запустити", "открой", "открыть", "open", "start"]
        has_open_word = any(w in text for w in open_words)

        if intent == "open_app":
            if not has_open_word:

                query = str(data.get("query", "")).strip() or text
                url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
                BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
                return CommandResult(True, f"Шукаю в Google: {query}.")
            target = str(data.get("target", "")).strip() or text
            app = AppLauncher.normalize_app_name(target)
            if app:
                return AppLauncher.open_app(app, self.config.get("preferred_browser", "Opera GX"), self.log)
            return None

        if intent == "google_search":
            query = str(data.get("query", "")).strip() or text
            url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
            BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
            return CommandResult(True, f"Шукаю в Google: {query}.")

        if intent == "youtube_search":
            query = str(data.get("query", "")).strip() or text
            url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
            BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
            return CommandResult(True, f"Шукаю на YouTube: {query}.")

        return None

    # ask_ai() — передає текстовий запит у Ollama.
    def ask_ai(self, text: str) -> CommandResult:
        answer = self.ai.ask(text)
        self.save_config()
        return CommandResult(True, answer, speak=bool(self.config.get("speak_ai_answers", False)))

    # open_url() — відкриває сайт у вибраному браузері.
    def open_url(self, url: str, message: str) -> CommandResult:
        ok, browser = BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
        low = url.lower()
        if "youtube.com" in low:
            self.set_input_mode("youtube_search")
        elif "google.com" in low or "google." in low:
            self.set_input_mode("google_search")
        return CommandResult(ok, ("Так, " + message[0].lower() + message[1:]).replace(".", f" у {browser}."))

    # create_folder() — створює папку Jarvis на робочому столі.
    def create_folder(self) -> CommandResult:
        DEFAULT_FOLDER.mkdir(parents=True, exist_ok=True)
        return CommandResult(True, f"Папку створено: {DEFAULT_FOLDER}")

    # alt_tab() — перемикає активне вікно через Alt+Tab.
    def alt_tab(self) -> CommandResult:
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            pyautogui.hotkey("alt", "tab")
            return CommandResult(True, "Перемикаю активне вікно.")
        except Exception:
            return CommandResult(False, "Для цієї функції потрібно встановити pyautogui.")

    # volume() — змінює гучність системи.
    def volume(self, direction: str) -> CommandResult:
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            pyautogui.press("volumeup" if direction == "up" else "volumedown", presses=3)
            return CommandResult(True, "Гучність змінено.")
        except Exception:
            return CommandResult(False, "Для керування гучністю потрібно встановити pyautogui.")

    # time_now() — повертає поточний час.
    def time_now(self) -> CommandResult:
        return CommandResult(True, "Поточний час: " + _dt.datetime.now().strftime("%H:%M"))

    # date_today() — повертає поточну дату.
    def date_today(self) -> CommandResult:
        return CommandResult(True, "Сьогодні: " + _dt.datetime.now().strftime("%d.%m.%Y"))

    # screen_analyze() — робить скріншот або аналізує екран залежно від налаштувань.
    def screen_analyze(self) -> CommandResult:
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            img = pyautogui.screenshot()
            img.save(SCREENSHOT_PATH)
        except Exception as e:
            return CommandResult(False, f"Не вдалося зробити скріншот. Потрібен pyautogui. Деталі: {e}")
        try:
            text = self.ai.analyze_screen(SCREENSHOT_PATH)
            return CommandResult(True, text, speak=False)
        except Exception as e:
            return CommandResult(False, f"Скріншот збережено. Деталі: {e}", speak=False)

    # help_text() — показує коротку довідку з доступними командами.
    def help_text(self) -> CommandResult:
        examples = [
            "Джарвіс, відкрий YouTube",
            "Джарвіс, відкрий Steam",
            "Джарвіс, відкрий Minecraft",
            "Джарвіс, відкрий Roblox",
            "Джарвіс, відкрий Discord",
            "Джарвіс, відкрий Spotify",
            "Джарвіс, знайди в Google погода Кривий Ріг",
            "Джарвіс, знайди на YouTube огляд iPhone",
            "Джарвіс, введи текст привіт",
            "Джарвіс, мишку вліво 200",
            "Джарвіс, клік",
            "Джарвіс, що на екрані",
            "Джарвіс, навчи команду дс як discord",
            "Джарвіс, спи",
            "Джарвіс, слухай",
        ]
        return CommandResult(True, "Приклади команд:\n" + "\n".join("• " + x for x in examples), speak=False)

# Клас GoogleSpeechWorker — окрема частина програми, яка відповідає за свою ділянку роботи.
class GoogleSpeechWorker:

    # __init__() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def __init__(self, engine: JarvisEngine, output_queue: queue.Queue):
        self.engine = engine
        self.output_queue = output_queue
        self.running = False
        self.thread: Optional[threading.Thread] = None

    # start() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def start(self) -> None:
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    # stop() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def stop(self) -> None:
        self.running = False

    # _run() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _run(self) -> None:
        try:
            # import speech_recognition as sr — підключає модуль speech_recognition для роботи програми.
            import speech_recognition as sr
        except Exception as e:
            self.output_queue.put(("error", f"Не встановлено SpeechRecognition/PyAudio: {e}"))
            self.running = False
            return
        recognizer = sr.Recognizer()
        recognizer.dynamic_energy_threshold = True
        language = self.engine.config.get("speech_language", "uk-UA")
        timeout = int(self.engine.config.get("voice_timeout_seconds", 5))
        phrase_limit = int(self.engine.config.get("phrase_time_limit_seconds", 8))
        try:
            with sr.Microphone() as source:
                self.output_queue.put(("log", "Калібрування мікрофона…"))
                recognizer.adjust_for_ambient_noise(source, duration=0.8)
                self.output_queue.put(("log", "Авто-голос запущено. Команди виконуються самі: 'відкрий YouTube', 'відкрий Steam'. Щоб вимкнути: 'Джарвіс, спи'."))
                while self.running:
                    try:
                        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
                        text = recognizer.recognize_google(audio, language=language).strip()
                        if text:
                            self.output_queue.put(("command", text))
                    except sr.WaitTimeoutError:
                        continue
                    except sr.UnknownValueError:
                        self.output_queue.put(("log", "Мовлення не розпізнано. Повторіть коротше."))
                    except sr.RequestError as e:
                        self.output_queue.put(("error", f"Google Speech Recognition недоступний. Перевірте інтернет. Деталі: {e}"))
                        break
        except Exception as e:
            self.output_queue.put(("error", f"Помилка голосового режиму: {e}"))
        finally:
            self.running = False
            self.output_queue.put(("log", "Голосовий режим зупинено."))

# Клас JarvisApp — створює головне графічне вікно програми.
class JarvisApp(tk.Tk):

    # __init__() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} — голосове керування комп'ютером")
        self.geometry("1120x760")
        self.minsize(980, 640)
        self.configure(bg="#0f172a")
        self.queue: queue.Queue = queue.Queue()
        self.engine = JarvisEngine(self.add_log, self.set_status)
        self.voice_worker = GoogleSpeechWorker(self.engine, self.queue)
        self.ai_busy = False
        self._build_style()
        self._build_ui()
        self.after(200, self.process_queue)
        self.after(900, self.check_ollama_background)

    # _build_style() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#0f172a")
        style.configure("Card.TFrame", background="#111827")
        style.configure("TLabel", background="#0f172a", foreground="#e5e7eb", font=("Segoe UI", 11))
        style.configure("Title.TLabel", font=("Segoe UI", 25, "bold"), foreground="#f8fafc", background="#0f172a")
        style.configure("Subtitle.TLabel", font=("Segoe UI", 11), foreground="#93c5fd", background="#0f172a")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=8)
        style.configure("Accent.TButton", background="#2563eb", foreground="white")

    # _build_ui() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_ui(self) -> None:
        header = ttk.Frame(self)
        header.pack(fill="x", padx=22, pady=(18, 8))
        ttk.Label(header, text="ДЖАРВІС", style="Title.TLabel").pack(anchor="w")
        ttk.Label(header, text="Українська система голосового керування ПК • автоматичне виконання голосу + локальна Ollama", style="Subtitle.TLabel").pack(anchor="w", pady=(2, 0))

        body = ttk.Frame(self)
        body.pack(fill="both", expand=True, padx=22, pady=12)
        left = ttk.Frame(body, style="Card.TFrame")
        left.pack(side="left", fill="both", expand=True, padx=(0, 10))
        right = ttk.Frame(body, style="Card.TFrame")
        right.pack(side="right", fill="y", padx=(10, 0))

        tk.Label(left, text="Журнал роботи системи", bg="#111827", fg="#f8fafc", font=("Segoe UI", 13, "bold")).pack(anchor="w", padx=14, pady=(14, 6))
        self.log_box = tk.Text(left, height=22, bg="#020617", fg="#d1d5db", insertbackground="white", relief="flat", font=("Consolas", 10), wrap="word")
        self.log_box.pack(fill="both", expand=True, padx=14, pady=(0, 12))
        command_frame = ttk.Frame(left, style="Card.TFrame")
        command_frame.pack(fill="x", padx=14, pady=(0, 14))
        self.command_var = tk.StringVar()
        self.command_entry = tk.Entry(command_frame, textvariable=self.command_var, bg="#1f2937", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 12))
        self.command_entry.pack(side="left", fill="x", expand=True, ipady=9)
        self.command_entry.bind("<Return>", lambda event: self.run_command())
        ttk.Button(command_frame, text="Виконати", command=self.run_command, style="Accent.TButton").pack(side="left", padx=(10, 0))

        tk.Label(right, text="Панель керування", bg="#111827", fg="#f8fafc", font=("Segoe UI", 13, "bold")).pack(anchor="w", padx=14, pady=(14, 10))
        self.status_var = tk.StringVar(value="Система готова")
        tk.Label(right, textvariable=self.status_var, bg="#111827", fg="#86efac", font=("Segoe UI", 10), wraplength=310, justify="left").pack(anchor="w", padx=14, pady=(0, 14))

        buttons = [
            ("Перевірити Ollama", self.check_ollama_button),
            ("▶ Запустити авто-голос", self.start_voice),
            ("■ Зупинити голос", self.stop_voice),
            ("🛌 Джарвіс спить/слухає", self.toggle_active),
            ("🤖 Запитати AI", self.ask_ai_dialog),
            ("🌐 Google", lambda: self.quick("відкрий google")),
            ("▶ YouTube", lambda: self.quick("відкрий ютуб")),
            ("🅞 Opera GX", lambda: self.quick("відкрий opera gx")),
            ("🎮 Steam", lambda: self.quick("відкрий steam")),
            ("🎲 Знайдені ігри/програми", self.show_installed_apps),
            ("💬 Discord", lambda: self.quick("відкрий discord")),
            ("🎵 Spotify", lambda: self.quick("відкрий spotify")),
            ("🖱 Клік мишкою", lambda: self.quick("клік")),
            ("Що на екрані", lambda: self.quick("що на екрані")),
            ("Налаштування", self.open_config),
            ("🧪 Приклади команд", self.show_help),
        ]
        for text, command in buttons:
            ttk.Button(right, text=text, command=command).pack(fill="x", padx=14, pady=3)

        tk.Label(right, text="Основний браузер:", bg="#111827", fg="#e5e7eb", font=("Segoe UI", 9)).pack(anchor="w", padx=14, pady=(10, 4))
        self.browser_var = tk.StringVar(value=self.engine.config.get("preferred_browser", "Opera GX"))
        ttk.Combobox(right, textvariable=self.browser_var, values=["Opera GX", "Chrome", "Edge", "Firefox", "Brave"], state="readonly", font=("Segoe UI", 9)).pack(fill="x", padx=14, pady=(0, 8), ipady=3)

        tk.Label(right, text="Модель Ollama:", bg="#111827", fg="#e5e7eb", font=("Segoe UI", 9)).pack(anchor="w", padx=14, pady=(6, 4))
        self.model_var = tk.StringVar(value=self.engine.config.get("ollama_model", "gemma3:1b"))
        tk.Entry(right, textvariable=self.model_var, bg="#1f2937", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 9)).pack(fill="x", padx=14, pady=(0, 8), ipady=6)

        self.speak_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_enabled", True)))
        ttk.Checkbutton(right, text="Озвучувати короткі відповіді", variable=self.speak_var, command=self.sync_settings_from_ui).pack(anchor="w", padx=14, pady=(4, 2))
        self.speak_ai_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_ai_answers", False)))
        ttk.Checkbutton(right, text="Озвучувати довгі AI-відповіді", variable=self.speak_ai_var, command=self.sync_settings_from_ui).pack(anchor="w", padx=14, pady=(2, 8))

        footer = ttk.Frame(self)
        footer.pack(fill="x", padx=22, pady=(0, 14))
        ttk.Label(footer, text=f"Версія {APP_VERSION} • авто-виконання голосу + контекстний пошук + українська озвучка + самонавчання").pack(anchor="w")

        self.add_log("Система Джарвіс запущена.")
        self.add_log("Команди відкриття програм виконуються напряму. Якщо програми немає — відкривається Google у вибраному браузері. Вдалі фрази запам'ятовуються.")
        self.add_log("Ollama відповідає українською та допомагає розбирати незрозумілі команди.")
        self.add_log("Голосовий режим виконує команди автоматично: скажіть 'відкрий YouTube' або 'відкрий Google'.")
        self.add_log("Після відкриття Google/YouTube скажіть просто запит, наприклад: 'новини України' або 'музика для навчання'.")
        self.add_log("Після відкриття Google або YouTube можна одразу говорити запит — Джарвіс сам введе його як пошук.")

    # add_log() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def add_log(self, text: str) -> None:
        timestamp = time.strftime("%H:%M:%S")
        self.log_box.insert("end", f"[{timestamp}] {text}\n")
        self.log_box.see("end")

    # set_status() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def set_status(self, text: str) -> None:
        self.status_var.set(text)

    # sync_settings_from_ui() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def sync_settings_from_ui(self) -> None:
        self.engine.config["ollama_model"] = self.model_var.get().strip() or "gemma3:1b"
        self.engine.config["preferred_browser"] = self.browser_var.get().strip() or "Opera GX"
        self.engine.config["speak_enabled"] = bool(self.speak_var.get())
        self.engine.config["speak_ai_answers"] = bool(self.speak_ai_var.get())
        self.engine.save_config()

    # run_command() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def run_command(self) -> None:
        text = self.command_var.get().strip()
        if not text:
            return
        self.sync_settings_from_ui()
        self.add_log(f"Користувач: {text}")

        norm = self.engine.normalize(text)
        direct = any(x in norm for x in ["відкрий", "запусти", "знайди", "пошук", "клік", "мишка", "миша", "введи текст", "введи в поле", "надрукуй текст", "впиши текст", "скрол", "погода", "новини", "новости"])
        command, _, _ = self.engine.match_command(norm)
        if not direct and (command is None or command == "ai_help"):
            self.ask_ai_async(text)
            return

        if command == "screen":
            self.ask_ai_async(text)
            return
        result = self.engine.execute(text)
        self.handle_result(result)

    # handle_result() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def handle_result(self, result: CommandResult):
        self.set_status(result.message)
        if result.speak:
            self.engine.speak(result.message)
        else:
            self.add_log("Джарвіс: " + result.message)
        if result.message.startswith("Завершую"):
            self.after(600, self.destroy)

    # ask_ai_async() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def ask_ai_async(self, text: str) -> None:
        if self.ai_busy:
            self.add_log("AI вже працює. Зачекайте кілька секунд.")
            return
        self.ai_busy = True
        self.set_status("Джарвіс обробляє запит…")
        # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def worker():
            result = self.engine.execute(text)
            self.queue.put(("ai_result", result))
        threading.Thread(target=worker, daemon=True).start()

    # ask_ai_direct_async() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def ask_ai_direct_async(self, text: str) -> None:
        """Кнопка AI завжди дає відповідь через Ollama і не виконує введення тексту/пошук/команди."""
        if self.ai_busy:
            self.add_log("AI вже працює. Зачекайте кілька секунд.")
            return
        self.sync_settings_from_ui()
        self.ai_busy = True
        self.add_log(f"Користувач до AI: {text}")
        self.set_status("Джарвіс думає через Ollama…")
        # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def worker():
            try:
                result = self.engine.ask_ai(text)
            except Exception as e:
                result = CommandResult(False, f"Помилка Ollama: {e}", speak=False)
            self.queue.put(("ai_result", result))
        threading.Thread(target=worker, daemon=True).start()

    # quick() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def quick(self, text: str) -> None:
        self.command_var.set(text)
        self.run_command()

    # ask_ai_dialog() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def ask_ai_dialog(self) -> None:
        text = self.command_var.get().strip() or "поясни коротко що таке голосовий асистент"
        self.ask_ai_direct_async(text)

    # show_help() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def show_help(self) -> None:
        result = self.engine.help_text()
        self.add_log(result.message)
        messagebox.showinfo("Приклади команд", result.message)

    # check_ollama_background() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def check_ollama_background(self) -> None:
        # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def worker():
            msg = self.engine.ai.check_status()
            self.queue.put(("log_status", msg))
        threading.Thread(target=worker, daemon=True).start()

    # check_ollama_button() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def check_ollama_button(self) -> None:
        self.sync_settings_from_ui()
        self.set_status("Перевіряю Ollama…")
        self.check_ollama_background()

    # start_voice() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def start_voice(self) -> None:
        self.sync_settings_from_ui()
        self.voice_worker.start()
        self.set_status("Голосовий режим запускається…")

    # stop_voice() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def stop_voice(self) -> None:
        self.voice_worker.stop()
        self.set_status("Голосовий режим зупиняється…")

    # toggle_active() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def toggle_active(self) -> None:
        current = bool(self.engine.config.get("assistant_active", True))
        self.engine.config["assistant_active"] = not current
        self.engine.save_config()
        msg = "Джарвіс слухає команди." if not current else "Джарвіс перейшов у режим очікування."
        self.set_status(msg)
        self.engine.speak(msg)

    # show_installed_apps() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def show_installed_apps(self) -> None:
        names = AppLauncher.list_installed_games_and_apps(80)
        if not names:
            self.add_log("Не знайшов ярлики програм/ігор у меню Пуск або на робочому столі.")
            return
        self.add_log("Знайдені програми/ігри, які можна відкривати голосом:")
        for name in names[:80]:
            self.add_log("• " + name)
        self.add_log("Скажіть: 'відкрий ' + назва, наприклад: 'відкрий Minecraft'.")
    # open_config() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def open_config(self) -> None:
        self.sync_settings_from_ui()
        try:
            if platform.system().lower() == "windows":
                os.startfile(CONFIG_PATH)
            else:
                subprocess.Popen(["xdg-open", str(CONFIG_PATH)])
        except Exception:
            messagebox.showinfo("Файл налаштувань", str(CONFIG_PATH))

    # process_queue() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def process_queue(self) -> None:
        while not self.queue.empty():
            kind, payload = self.queue.get_nowait()
            if kind == "command":
                self.add_log(f"Голос: {payload}")
                self.command_var.set(payload)
                self.set_status("Почув команду. Виконую автоматично…")
                # voice_job() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
                def voice_job(text=payload):
                    try:
                        result = self.engine.process_voice_text(text)
                    except Exception as e:
                        result = CommandResult(False, f"Помилка обробки голосової команди: {e}", speak=False)
                    self.queue.put(("voice_result", result))
                threading.Thread(target=voice_job, daemon=True).start()
            elif kind == "voice_result":
                if payload is not None:
                    self.handle_result(payload)
            elif kind == "ai_result":
                self.ai_busy = False
                self.handle_result(payload)
            elif kind == "error":
                self.add_log("Помилка: " + payload)
                self.set_status(payload)
                messagebox.showwarning("Голосовий режим", payload)
            elif kind == "log_status":
                self.add_log(payload)
                self.set_status(payload)
            else:
                self.add_log(str(payload))
        self.after(200, self.process_queue)

DEFAULT_SITE_ALIASES_36 = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "вікіпедія": "https://uk.wikipedia.org",
    "wikipedia": "https://uk.wikipedia.org",
    "megogo": "https://megogo.net/ua",
    "sweet tv": "https://sweet.tv",
    "netflix": "https://www.netflix.com",
    "crunchyroll": "https://www.crunchyroll.com",
    "myanimelist": "https://myanimelist.net",
    "аніме": "https://www.google.com/search?q=" + urllib.parse.quote("дивитися аніме легально українською"),
    "аниме": "https://www.google.com/search?q=" + urllib.parse.quote("дивитися аніме легально українською"),
    "фільми": "https://www.google.com/search?q=" + urllib.parse.quote("дивитися фільми онлайн легально українською"),
    "фильмы": "https://www.google.com/search?q=" + urllib.parse.quote("дивитися фільми онлайн легально українською"),
    "серіали": "https://www.google.com/search?q=" + urllib.parse.quote("дивитися серіали онлайн легально українською"),
    "сериалы": "https://www.google.com/search?q=" + urllib.parse.quote("дивитися серіали онлайн легально українською"),
}

_OLD_JARVIS_INIT_36 = JarvisEngine.__init__
# _jarvis_init_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_init_36(self, log_callback, status_callback):
    _OLD_JARVIS_INIT_36(self, log_callback, status_callback)
    changed = False
    defaults = {
        "mouse_step": 220,
        "mouse_duration": 0.08,
        "scroll_step": 7,
        "auto_screen_enabled": True,
        "website_learning_enabled": True,
        "screen_vision_hint": "Для екрана використовується створення скріншота",
    }
    for k, v in defaults.items():
        if k not in self.config:
            self.config[k] = v
            changed = True
    self.learned.setdefault("site_aliases", {})
    self.learned.setdefault("open_memory", {})
    if changed:
        self.save_config()
JarvisEngine.__init__ = _jarvis_init_36

# _site_aliases_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _site_aliases_36(engine):
    aliases = dict(DEFAULT_SITE_ALIASES_36)
    aliases.update(engine.learned.get("site_aliases", {}))
    return aliases

# _clean_open_target_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _clean_open_target_36(text: str) -> str:
    t = text.strip().lower()
    t = re.sub(r"^(відкрий|відкрити|запусти|открой|открыть|open)\s+", "", t).strip()
    t = t.replace("сайт ", "").replace("website ", "").strip()
    return t

# _open_website_by_target_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _open_website_by_target_36(engine, target: str) -> Optional[CommandResult]:
    target = target.strip().lower()
    if not target:
        return None
    aliases = _site_aliases_36(engine)

    if re.search(r"[a-z0-9\-]+\.[a-z]{2,}", target, flags=re.I):
        url = target
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        ok, browser = BrowserLauncher.open_url(url, engine.config.get("preferred_browser", "Opera GX"))
        return CommandResult(ok, f"Так, відкриваю сайт {target} у {browser}.")

    for name, url in aliases.items():
        if name.lower() in target or target in name.lower() or SequenceMatcher(None, target, name.lower()).ratio() >= 0.82:
            ok, browser = BrowserLauncher.open_url(url, engine.config.get("preferred_browser", "Opera GX"))
            engine.learned.setdefault("open_memory", {})[target] = {"type": "site", "url": url, "time": time.time()}
            engine.save_config()
            return CommandResult(ok, f"Так, відкриваю {name} у {browser}.")
    return None

# _try_learn_alias_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_learn_alias_36(self, text: str) -> Optional[CommandResult]:

    if any(x in text for x in ["запамятай сайт", "запам'ятай сайт", "навчи сайт", "додай сайт"]):
        m = re.search(r"(?:запамятай сайт|запам'ятай сайт|навчи сайт|додай сайт)\s+(.+?)\s+(?:як|это|це|=)\s+(.+)$", text, flags=re.I)
        if not m:
            return CommandResult(False, "Скажіть так: запам'ятай сайт аніме як https://site.com")
        name = m.group(1).strip().lower()
        url = m.group(2).strip()
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        self.learned.setdefault("site_aliases", {})[name] = url
        self.save_config()
        return CommandResult(True, f"Запам'ятав сайт '{name}'. Тепер можна сказати: відкрий {name}.")

    if any(x in text for x in ["коли я кажу", "когда я говорю"]):
        m = re.search(r"(?:коли я кажу|когда я говорю)\s+(.+?)\s+(?:відкривай|открывай|відкрий|открой)\s+(.+)$", text, flags=re.I)
        if m:
            phrase = m.group(1).strip().lower()
            target = m.group(2).strip().lower()
            site = _open_website_by_target_36(self, target)
            if site:

                mem = self.learned.get("open_memory", {}).get(target)
                url = mem.get("url") if isinstance(mem, dict) else None
                if url:
                    self.learned.setdefault("site_aliases", {})[phrase] = url
                    self.save_config()
                    return CommandResult(True, f"Запам'ятав: '{phrase}' відкриватиме {target}.")
            app = AppLauncher.normalize_app_name(target)
            if app:
                self.learned.setdefault("aliases", {})[phrase] = "open_" + app.replace(" ", "_").replace(".", "_")
                self.save_config()
                return CommandResult(True, f"Запам'ятав: '{phrase}' відкриватиме {app}.")
    return _OLD_TRY_LEARN_ALIAS_36(self, text)

_OLD_TRY_LEARN_ALIAS_36 = JarvisEngine.try_learn_alias
JarvisEngine.try_learn_alias = _try_learn_alias_36

# _try_mouse_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_mouse_36(self, text: str) -> Optional[CommandResult]:

    if any(x in text for x in ["чутливість миш", "чувствительность мыш", "швидкість миш", "скорость мыш"]):
        nums = re.findall(r"\d+", text)
        if nums:
            step = min(1200, max(20, int(nums[0])))
            self.config["mouse_step"] = step
            self.save_config()
            return CommandResult(True, f"Чутливість миші встановлено: {step} пікселів.")
        if any(x in text for x in ["більше", "швидше", "быстрее", "вище"]):
            step = min(1200, int(self.config.get("mouse_step", 220)) + 60)
            self.config["mouse_step"] = step
            self.save_config()
            return CommandResult(True, f"Збільшив чутливість миші до {step}.")
        if any(x in text for x in ["менше", "повільніше", "медленнее", "нижче"]):
            step = max(20, int(self.config.get("mouse_step", 220)) - 60)
            self.config["mouse_step"] = step
            self.save_config()
            return CommandResult(True, f"Зменшив чутливість миші до {step}.")
        return CommandResult(True, f"Поточна чутливість миші: {self.config.get('mouse_step', 220)} пікселів.")

    if any(x in text for x in ["чутливість прокрут", "скорость прокрут", "швидкість прокрут"]):
        nums = re.findall(r"\d+", text)
        if nums:
            step = min(30, max(1, int(nums[0])))
            self.config["scroll_step"] = step
            self.save_config()
            return CommandResult(True, f"Швидкість прокрутки встановлено: {step}.")

    mouse_words = ["миша", "мишку", "курсор", "клік", "клик", "клацни", "скрол", "прокрути", "листай", "колесо"]
    direction_words = ["вліво", "вправо", "вгору", "вверх", "вниз", "влево"]
    if not any(x in text for x in mouse_words + direction_words):
        return None
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
    except Exception:
        return CommandResult(False, "Для керування мишею потрібно встановити pyautogui: pip install pyautogui")

    amount = int(self.config.get("mouse_step", 220))
    duration = float(self.config.get("mouse_duration", 0.08))
    nums = re.findall(r"\d+", text)
    if nums and not any(x in text for x in ["чутлив", "скорость", "швидкість"]):
        amount = min(1600, max(5, int(nums[0])))
    scroll_step = int(self.config.get("scroll_step", 7))
    if "прокрути" in text or "скрол" in text or "листай" in text or "колесо" in text:
        if nums:
            scroll_step = min(35, max(1, int(nums[0])))
        if any(x in text for x in ["вгору", "вверх"]):
            pyautogui.scroll(scroll_step)
            return CommandResult(True, f"Прокручую вгору на {scroll_step}.")
        pyautogui.scroll(-scroll_step)
        return CommandResult(True, f"Прокручую вниз на {scroll_step}.")
    if any(x in text for x in ["вліво", "влево"]):
        pyautogui.moveRel(-amount, 0, duration=duration)
        return CommandResult(True, f"Рухаю мишку вліво на {amount}.")
    if "вправо" in text:
        pyautogui.moveRel(amount, 0, duration=duration)
        return CommandResult(True, f"Рухаю мишку вправо на {amount}.")
    if any(x in text for x in ["вгору", "вверх"]):
        pyautogui.moveRel(0, -amount, duration=duration)
        return CommandResult(True, f"Рухаю мишку вгору на {amount}.")
    if "вниз" in text:
        pyautogui.moveRel(0, amount, duration=duration)
        return CommandResult(True, f"Рухаю мишку вниз на {amount}.")
    if any(x in text for x in ["подвійний клік", "двойной клик"]):
        pyautogui.doubleClick()
        return CommandResult(True, "Виконую подвійний клік.")
    if any(x in text for x in ["клік", "клик", "клацни", "натисни мишкою"]):
        pyautogui.click()
        return CommandResult(True, "Натискаю мишкою.")
    return None
JarvisEngine.try_mouse = _try_mouse_36

# _continue_context_input_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _continue_context_input_36(self, text: str) -> Optional[CommandResult]:

    if any(x in text for x in ["миша", "мишку", "курсор", "клік", "клик", "прокрути", "скрол", "вліво", "вправо", "вниз", "вгору", "вверх"]):
        return None
    return _OLD_CONTEXT_36(self, text)
_OLD_CONTEXT_36 = JarvisEngine.continue_context_input
JarvisEngine.continue_context_input = _continue_context_input_36

# _try_search_commands_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_search_commands_36(self, text: str) -> Optional[CommandResult]:

    if any(text.startswith(x) for x in ["відкрий сайт", "відкрити сайт", "відкрий", "запусти"]):
        target = _clean_open_target_36(text)
        site_res = _open_website_by_target_36(self, target)
        if site_res:
            return site_res
    return _OLD_SEARCH_36(self, text)
_OLD_SEARCH_36 = JarvisEngine.try_search_commands
JarvisEngine.try_search_commands = _try_search_commands_36

# _try_open_app_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_open_app_36(self, text: str) -> Optional[CommandResult]:
    if not any(x in text for x in ["відкрий", "запусти", "open", "открыть"]):
        return None
    app_text = _clean_open_target_36(text)

    site_res = _open_website_by_target_36(self, app_text)
    if site_res:
        return site_res
    app = AppLauncher.normalize_app_name(app_text)
    if app:
        res = AppLauncher.open_app(app, self.config.get("preferred_browser", "Opera GX"), self.log)
        if res.ok:
            self.learned.setdefault("open_memory", {})[app_text] = {"type": "app", "target": app, "time": time.time()}
            self.save_config()
        return res
    target = AppLauncher.find_game_target(app_text)
    if target:
        target_path, display_name = target
        try:
            if target_path.startswith("steam://"):
                os.startfile(target_path) if platform.system().lower() == "windows" else webbrowser.open(target_path)
            else:
                os.startfile(target_path) if platform.system().lower() == "windows" else subprocess.Popen([target_path])
            self.learned.setdefault("open_memory", {})[app_text] = {"type": "game", "target": target_path, "name": display_name, "time": time.time()}
            self.learned.setdefault("aliases", {})[app_text] = "open_custom:" + app_text
            self.save_config()
            return CommandResult(True, f"Так, відкриваю {display_name}.")
        except Exception as e:
            return CommandResult(False, f"Знайшов {display_name}, але не зміг запустити. Деталі: {e}")

    url = "https://www.google.com/search?q=" + urllib.parse.quote(app_text)
    ok, browser = BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
    return CommandResult(False, f"Я не знайшов '{app_text}' на комп'ютері. Відкриваю пошук у {browser}.")
JarvisEngine.try_open_app = _try_open_app_36

# _choose_model_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _choose_model_36(self, screen: bool = False) -> str:
    models = self.installed_models()
    wanted = self.screen_model if screen else self.model
    if wanted in models:
        return wanted
    if screen:
        preferred = ["llava", "llava:7b", "llama3.2-vision", "llama3.2-vision:11b", "minicpm-v", "bakllava"]
        for pref in preferred:
            for m in models:
                if m.lower().split(":")[0] == pref.lower().split(":")[0] or pref.lower().split(":")[0] in m.lower():
                    self.config["ollama_vision_model"] = m
                    return m
        raise RuntimeError("Для цієї дії використовується збереження скріншота")
    base = wanted.split(":")[0]
    for m in models:
        if m.split(":")[0] == base:
            return m
    if models:
        self.config["ollama_model"] = models[0]
        return models[0]
    raise RuntimeError("Ollama працює, але моделей немає. Виконайте: ollama pull gemma3:1b")
OllamaAssistant.choose_model = _choose_model_36

# _analyze_screen_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _analyze_screen_36(self, image_path: Path) -> str:
    model = self.choose_model(True)
    img64 = base64.b64encode(image_path.read_bytes()).decode("ascii")
    prompt = (
        "Ти режим зору асистента Джарвіс. Опиши українською, що видно на скріншоті екрана. "
        "Особливо зверни увагу на відкриті програми, поля пошуку, кнопки, помилки та що користувачу можна зробити далі. "
        "Відповідай коротко і практично."
    )
    payload = {"model": model, "prompt": prompt, "images": [img64], "stream": False, "options": {"temperature": 0.1, "num_predict": 350}}
    data = self._request_json("/api/generate", payload=payload)
    return str(data.get("response", "")).strip() or "Не вдалося отримати опис екрана."
OllamaAssistant.analyze_screen = _analyze_screen_36

# _help_text_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _help_text_36(self) -> CommandResult:
    examples = [
        "Джарвіс, відкрий YouTube",
        "Джарвіс, відкрий Minecraft / Dota 2 / Steam",
        "Джарвіс, відкрий аніме",
        "Джарвіс, відкрий фільми",
        "Джарвіс, запам'ятай сайт аніме як https://site.com",
        "Джарвіс, мишку вниз",
        "Джарвіс, мишку вправо 400",
        "Джарвіс, прокрути вниз 10",
        "Джарвіс, чутливість миші 300",
        "Джарвіс, що на екрані",
        "Джарвіс, коли я кажу мультики відкривай YouTube",
        "Джарвіс, навчи гру майнкрафт шлях C:\\Games\\Minecraft\\MinecraftLauncher.exe",
    ]
    return CommandResult(True, "Приклади команд:\n" + "\n".join("• " + x for x in examples), speak=False)
JarvisEngine.help_text = _help_text_36

_OLD_BUILD_UI_36 = JarvisApp._build_ui
# _build_ui_36() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_36(self):
    _OLD_BUILD_UI_36(self)
    try:
        self.add_log("Версія 3.6: додано чутливість миші, прокрутку, бачення екрана, вивчені сайти та кращу пам'ять команд.")
        self.add_log("Для зору екрана встановіть: ollama pull llava:7b")
        self.add_log("Щоб навчити сайт: 'запам'ятай сайт аніме як https://site.com'.")
        self.add_log("Миша: 'чутливість миші 300', 'мишку вправо 400', 'прокрути вниз 10'.")
    except Exception:
        pass
JarvisApp._build_ui = _build_ui_36

# APP_VERSION — номер версії програми.
APP_VERSION = "3.7-UA-Control-Scan-Dictation"
INSTALLED_INDEX_PATH = BASE_DIR / "installed_apps_index.json"

DEFAULT_CONFIG.setdefault("mouse_sensitivity", 220)
DEFAULT_CONFIG.setdefault("scroll_amount", 6)
DEFAULT_CONFIG.setdefault("voice_pause_threshold", 1.25)
DEFAULT_CONFIG.setdefault("voice_phrase_time_limit_seconds", 12)
DEFAULT_CONFIG.setdefault("tts_rate", "+0%")
DEFAULT_CONFIG.setdefault("dictation_after_open", True)
DEFAULT_CONFIG.setdefault("scan_all_drives", True)

# _safe_startfile_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _safe_startfile_37(path_or_uri: str):
    if platform.system().lower() == "windows":
        os.startfile(path_or_uri)
    else:
        if path_or_uri.startswith(("http://", "https://", "steam://")):
            webbrowser.open(path_or_uri)
        else:
            subprocess.Popen([path_or_uri])

# _normalize_name_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _normalize_name_37(text: str) -> str:
    text = (text or "").lower().replace("ё", "е")
    repl = {
        "стим": "steam", "стім": "steam", "діскорд": "discord", "дискорд": "discord",
        "спотифай": "spotify", "спотіфай": "spotify", "майнкрафт": "minecraft",
        "роблокс": "roblox", "фортнайт": "fortnite", "валорант": "valorant",
        "дота": "dota 2", "кс": "counter strike", "контра": "counter strike",
        "гта": "gta", "калькулятор": "calculator", "блокнот": "notepad", "нотатник": "notepad",
        "опера": "opera gx", "ютуб": "youtube", "гугл": "google",
    }
    for a,b in repl.items():
        text = text.replace(a,b)
    text = re.sub(r"[^а-яіїєa-z0-9\s\.\-_]", " ", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", text).strip()

# _score_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _score_37(query: str, name: str) -> float:
    q = _normalize_name_37(query)
    n = _normalize_name_37(name)
    if not q or not n:
        return 0.0
    if q == n:
        return 1.0
    if q in n or n in q:
        return 0.94
    qw, nw = set(q.split()), set(n.split())
    overlap = len(qw & nw) / max(1, len(qw | nw))
    return max(SequenceMatcher(None, q, n).ratio(), overlap)

# _index_add_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _index_add_37(index: dict, name: str, target: str, kind: str):
    name = (name or "").strip()
    target = (target or "").strip()
    if not name or not target:
        return
    low = name.lower()
    bad = ["uninstall", "unins", "setup", "install", "update", "crash", "report", "helper", "service", "redist"]
    if any(x in low for x in bad):
        return
    key = _normalize_name_37(name)
    if not key:
        return
    old = index.get(key)
    if not old or len(name) < len(old.get("name", name)) + 20:
        index[key] = {"name": name, "target": target, "kind": kind, "time": time.time()}

@classmethod
# _full_scan_computer_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _full_scan_computer_37(cls, log: Optional[Callable[[str], None]] = None, max_seconds: float = 45.0) -> dict:
    """Сканує ярлики, Steam-ігри і типові папки. Результат зберігається в installed_apps_index.json."""
    started = time.time()
    index = {}
    # logmsg() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def logmsg(msg):
        if log:
            try: log(msg)
            except Exception: pass

    logmsg("Сканую меню Пуск і робочий стіл…")
    for base in cls.start_menu_dirs():
        if time.time() - started > max_seconds: break
        if not base.exists(): continue
        for ext in ("*.lnk", "*.url", "*.exe"):
            try:
                for item in base.rglob(ext):
                    _index_add_37(index, item.stem, str(item), "shortcut")
            except Exception:
                pass

    logmsg("Сканую Steam-бібліотеки…")
    try:
        for lib in cls.steam_library_dirs():
            steamapps = lib / "steamapps"
            if not steamapps.exists(): continue
            for manifest in steamapps.glob("appmanifest_*.acf"):
                try:
                    txt = manifest.read_text(encoding="utf-8", errors="ignore")
                    appid = re.search(r'"appid"\s+"(\d+)"', txt)
                    name = re.search(r'"name"\s+"([^\"]+)"', txt)
                    if appid and name:
                        _index_add_37(index, name.group(1), f"steam://rungameid/{appid.group(1)}", "steam")
                except Exception:
                    pass
    except Exception as e:
        logmsg(f"Steam-сканування пропущено: {e}")

    logmsg("Сканую типові папки програм та ігор…")
    roots = []
    try:
        roots.extend(cls.common_scan_roots())
    except Exception:
        pass

    for drive in "CDEFGH":
        for tail in ["Games", "Program Files", "Program Files (x86)", "Epic Games", "Riot Games", "XboxGames", "SteamLibrary"]:
            pp = Path(f"{drive}:\\") / tail
            if pp.exists(): roots.append(pp)

    uniq=[]; seen=set()
    for r in roots:
        k=str(r).lower()
        if k not in seen and r.exists():
            seen.add(k); uniq.append(r)
    ignore_dirs = ["\\windows\\", "\\temp", "\\cache", "\\node_modules", "\\python", "\\drivers", "\\winsxs", "\\appdata\\local\\packages"]
    for root in uniq:
        if time.time() - started > max_seconds:
            logmsg("Час сканування вичерпано. Частина програм уже збережена.")
            break
        try:
            for dirpath, dirnames, filenames in os.walk(root):
                if time.time() - started > max_seconds: break
                low_dir = dirpath.lower()
                if any(x in low_dir for x in ignore_dirs):
                    dirnames[:] = []
                    continue

                rel_depth = len(Path(dirpath).parts) - len(root.parts)
                if rel_depth > 5:
                    dirnames[:] = []
                    continue
                for fn in filenames:
                    if not fn.lower().endswith(".exe"):
                        continue
                    path = Path(dirpath) / fn
                    display = path.stem

                    if display.lower() in ["launcher", "start", "game", "client", "play"] and path.parent.name:
                        display = path.parent.name
                    _index_add_37(index, display, str(path), "exe")
        except Exception:
            continue
    write_json(INSTALLED_INDEX_PATH, index)
    logmsg(f"Сканування завершено. Знайдено {len(index)} програм/ігор.")
    return index
AppLauncher.full_scan_computer = _full_scan_computer_37

# _find_in_index_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _find_in_index_37(query: str) -> Optional[Tuple[str, str, str]]:
    index = read_json(INSTALLED_INDEX_PATH, {})
    if not index:
        return None
    best_key, best_item, best_score = None, None, 0.0
    for key, item in index.items():
        score = max(_score_37(query, key), _score_37(query, item.get("name", "")))
        if score > best_score:
            best_key, best_item, best_score = key, item, score
    if best_item and best_score >= 0.58:
        return best_item.get("target", ""), best_item.get("name", best_key), best_item.get("kind", "unknown")
    return None

_OLD_LOAD_CONFIG_37 = JarvisEngine.load_config
# _load_config_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _load_config_37(self) -> Dict:
    cfg = _OLD_LOAD_CONFIG_37(self)
    for k, v in {
        "mouse_sensitivity": 220,
        "scroll_amount": 6,
        "voice_pause_threshold": 1.25,
        "voice_phrase_time_limit_seconds": 12,
        "tts_rate": "+0%",
        "dictation_after_open": True,
        "scan_all_drives": True,
    }.items():
        cfg.setdefault(k, v)
    return cfg
JarvisEngine.load_config = _load_config_37

# _try_mouse_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_mouse_37(self, text: str) -> Optional[CommandResult]:
    mouse_words = ["миша", "мишку", "курсор", "клік", "клик", "клацни", "скрол", "прокрути", "листай"]
    if not any(x in text for x in mouse_words + ["вправо", "вліво", "влево", "вниз", "вгору", "вверх"]):
        return None
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
    except Exception:
        return CommandResult(False, "Для керування мишею потрібно встановити pyautogui.")
    try:
        base_amount = int(self.config.get("mouse_sensitivity", 220))
    except Exception:
        base_amount = 220
    try:
        scroll_amount = int(self.config.get("scroll_amount", 6))
    except Exception:
        scroll_amount = 6
    nums = re.findall(r"\d+", text)
    amount = min(2500, max(5, int(nums[0]))) if nums else max(5, base_amount)
    duration = 0.10 if amount < 400 else 0.18
    if any(x in text for x in ["подвійний клік", "двойной клик", "два кліки"]):
        pyautogui.doubleClick()
        return CommandResult(True, "Так, виконую подвійний клік.")
    if any(x in text for x in ["клік", "клик", "клацни", "натисни мишкою"]):
        pyautogui.click()
        return CommandResult(True, "Так, натискаю мишкою.")
    if "скрол" in text or "прокрути" in text or "листай" in text:
        steps = min(60, max(1, int(nums[0]))) if nums else max(1, scroll_amount)
        if any(x in text for x in ["вгору", "вверх"]):
            pyautogui.scroll(steps)
            return CommandResult(True, f"Так, прокручую вгору на {steps}.")
        pyautogui.scroll(-steps)
        return CommandResult(True, f"Так, прокручую вниз на {steps}.")
    if any(x in text for x in ["вліво", "влево"]):
        pyautogui.moveRel(-amount, 0, duration=duration)
        return CommandResult(True, f"Так, рухаю мишку вліво на {amount}.")
    if "вправо" in text:
        pyautogui.moveRel(amount, 0, duration=duration)
        return CommandResult(True, f"Так, рухаю мишку вправо на {amount}.")
    if any(x in text for x in ["вгору", "вверх"]):
        pyautogui.moveRel(0, -amount, duration=duration)
        return CommandResult(True, f"Так, рухаю мишку вгору на {amount}.")
    if "вниз" in text:
        pyautogui.moveRel(0, amount, duration=duration)
        return CommandResult(True, f"Так, рухаю мишку вниз на {amount}.")
    return None
JarvisEngine.try_mouse = _try_mouse_37

# _paste_text_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _paste_text_37(content: str) -> CommandResult:
    try:
        # import pyautogui, pyperclip — підключає модуль pyautogui, для роботи програми.
        import pyautogui, pyperclip
        pyperclip.copy(content)
        pyautogui.hotkey("ctrl", "v")
        return CommandResult(True, f"Так, записую: {content[:80]}.")
    except Exception as e:
        return CommandResult(False, f"Не можу ввести текст. Встановіть pyautogui і pyperclip. Деталі: {e}")

_OLD_TRY_TYPE_TEXT_37 = JarvisEngine.try_type_text
# _try_type_text_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_type_text_37(self, raw: str, text: str) -> Optional[CommandResult]:

    explicit = ["введи текст", "введи", "надрукуй текст", "надрукуй", "впиши текст", "впиши", "запиши текст", "запиши", "напечатай текст", "напечатай"]
    for trig in explicit:
        if text.startswith(trig):
            content = text[len(trig):].strip()
            if not content:
                return CommandResult(False, "Скажіть, який текст потрібно записати.")
            return _paste_text_37(content)
    return _OLD_TRY_TYPE_TEXT_37(self, raw, text)
JarvisEngine.try_type_text = _try_type_text_37

_OLD_CONTINUE_CONTEXT_37 = JarvisEngine.continue_context_input
# _continue_context_input_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _continue_context_input_37(self, text: str) -> Optional[CommandResult]:
    if self.input_mode in ["dictation", "calculator_input"] and time.time() <= self.input_expires:
        if self.is_command_like(text):
            return None
        if self.input_mode == "calculator_input":
            expr = text.replace("плюс", "+").replace("мінус", "-").replace("минус", "-").replace("помножити на", "*").replace("умножить на", "*").replace("поділити на", "/").replace("разделить на", "/")
            res = _paste_text_37(expr)
            if res.ok:
                try:
                    # import pyautogui — підключає модуль pyautogui для роботи програми.
                    import pyautogui
                    pyautogui.press("enter")
                except Exception:
                    pass
                self.set_input_mode("calculator_input")
                res.message = f"Так, вводжу в калькулятор: {expr}."
            return res
        res = _paste_text_37(text)
        if res.ok:
            self.set_input_mode("dictation")
        return res
    return _OLD_CONTINUE_CONTEXT_37(self, text)
JarvisEngine.continue_context_input = _continue_context_input_37

_OLD_TRY_OPEN_APP_37 = JarvisEngine.try_open_app
# _try_open_app_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_open_app_37(self, text: str) -> Optional[CommandResult]:
    if not any(x in text for x in ["відкрий", "запусти", "open", "открыть"]):
        return None
    app_text = re.sub(r"^(відкрий|запусти|open|открыть)\s+", "", text).strip()

    write_match = re.search(r"(?:і|и)\s+(?:напиши|запиши|введи|надрукуй)\s+(.+)$", app_text)
    text_to_write = write_match.group(1).strip() if write_match else ""
    app_clean = re.sub(r"\s+(?:і|и)\s+(?:напиши|запиши|введи|надрукуй)\s+.+$", "", app_text).strip()

    norm = _normalize_name_37(app_clean)
    if norm in ["notepad", "блокнот", "нотатник"]:
        try:
            subprocess.Popen(["notepad.exe"])
            time.sleep(0.8)
            self.set_input_mode("dictation")
            if text_to_write:
                _paste_text_37(text_to_write)
                return CommandResult(True, f"Так, відкриваю блокнот і записую: {text_to_write[:80]}.")
            return CommandResult(True, "Так, відкриваю блокнот. Можете диктувати текст, я буду записувати.")
        except Exception as e:
            return CommandResult(False, f"Не вдалося відкрити блокнот: {e}")
    if norm in ["calculator", "калькулятор"]:
        try:
            subprocess.Popen(["calc.exe"])
            time.sleep(0.8)
            self.set_input_mode("calculator_input")
            return CommandResult(True, "Так, відкриваю калькулятор. Можете сказати приклад, я введу його.")
        except Exception as e:
            return CommandResult(False, f"Не вдалося відкрити калькулятор: {e}")

    found = _find_in_index_37(app_clean)
    if found:
        target, name, kind = found
        try:
            _safe_startfile_37(target)
            self.learned.setdefault("open_memory", {})[app_clean] = {"type": kind, "target": target, "name": name, "time": time.time()}
            self.learned.setdefault("aliases", {})[app_clean] = "open_custom:" + app_clean
            self.save_config()
            return CommandResult(True, f"Так, відкриваю {name}.")
        except Exception as e:
            self.log(f"Знайшов у скануванні, але не зміг відкрити {target}: {e}")
    return _OLD_TRY_OPEN_APP_37(self, text)
JarvisEngine.try_open_app = _try_open_app_37

# _create_folder_named_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _create_folder_named_37(self, name: Optional[str] = None) -> CommandResult:
    try:
        if not name:
            name = "Нова папка Джарвіс " + _dt.datetime.now().strftime("%Y-%m-%d %H-%M")
        safe = re.sub(r"[\\/:*?\"<>|]", " ", name).strip() or "Нова папка"
        DEFAULT_FOLDER.mkdir(parents=True, exist_ok=True)
        path = DEFAULT_FOLDER / safe
        path.mkdir(parents=True, exist_ok=True)
        if platform.system().lower() == "windows":
            os.startfile(str(path))
        self.learned.setdefault("folders", {})[safe.lower()] = str(path)
        self.save_config()
        return CommandResult(True, f"Так, створюю папку {safe} і відкриваю її.")
    except Exception as e:
        return CommandResult(False, f"Не вдалося створити папку: {e}")

_OLD_EXECUTE_INNER_37 = JarvisEngine._execute_inner
# _execute_inner_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_37(self, raw_text: str, text: str) -> CommandResult:

    if text.startswith("створи папку") or text.startswith("створити папку") or text.startswith("создай папку"):
        name = re.sub(r"^(створи папку|створити папку|создай папку)\s*", "", text).strip()
        return _create_folder_named_37(self, name if name else None)
    return _OLD_EXECUTE_INNER_37(self, raw_text, text)
JarvisEngine._execute_inner = _execute_inner_37

_OLD_SPEAK_37 = JarvisEngine.speak
# _speak_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _speak_37(self, text: str, force: bool = False) -> None:
    self.log(f"Джарвіс: {text}")
    if not self.config.get("speak_enabled", True):
        return
    clean_text = str(text).replace("\n", " ").strip()[:450]
    if not clean_text:
        return
    engine = str(self.config.get("tts_engine", "edge_tts")).lower()
    if engine == "edge_tts":
        try:
            # import asyncio, tempfile — підключає модуль asyncio, для роботи програми.
            import asyncio, tempfile
            # import edge_tts — підключає модуль edge_tts для роботи програми.
            import edge_tts
            voice = str(self.config.get("edge_tts_voice", "uk-UA-OstapNeural"))
            rate = str(self.config.get("tts_rate", "+0%"))
            out = Path(tempfile.gettempdir()) / f"jarvis_ua_voice_{int(time.time()*1000)}.mp3"
            async def _make_voice():
                communicate = edge_tts.Communicate(clean_text, voice, rate=rate)
                await communicate.save(str(out))
            asyncio.run(_make_voice())
            if platform.system().lower() == "windows":
                ms = max(900, min(25000, len(clean_text) * 85))
                ps = (
                    f"Add-Type -AssemblyName presentationCore; "
                    f"$p=New-Object System.Windows.Media.MediaPlayer; $p.Open([Uri]'{out.as_uri()}'); "
                    f"$p.Play(); Start-Sleep -Milliseconds {ms}; $p.Close()"
                )
                subprocess.Popen(["powershell", "-NoProfile", "-Command", ps], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return
        except Exception as e:
            self.log(f"edge-tts не спрацював, пробую системний голос. Деталі: {e}")

    return _OLD_SPEAK_37(self, text, force)
JarvisEngine.speak = _speak_37

# _google_worker_run_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _google_worker_run_37(self):
    try:
        # import speech_recognition as sr — підключає модуль speech_recognition для роботи програми.
        import speech_recognition as sr
    except Exception as e:
        self.output_queue.put(("error", f"Не встановлено SpeechRecognition/PyAudio: {e}"))
        return
    self.running = True
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True
    try:
        recognizer.pause_threshold = float(self.engine.config.get("voice_pause_threshold", 1.25))
        recognizer.non_speaking_duration = min(1.0, max(0.3, recognizer.pause_threshold / 2))
    except Exception:
        recognizer.pause_threshold = 1.25
    language = self.engine.config.get("speech_language", "uk-UA")
    timeout = int(self.engine.config.get("voice_timeout_seconds", 5))
    phrase_limit = int(self.engine.config.get("voice_phrase_time_limit_seconds", self.engine.config.get("phrase_time_limit_seconds", 12)))
    try:
        with sr.Microphone() as source:
            self.output_queue.put(("log", "Калібрування мікрофона…"))
            recognizer.adjust_for_ambient_noise(source, duration=0.9)
            self.output_queue.put(("log", f"Авто-голос запущено. Пауза: {recognizer.pause_threshold} c, максимум фрази: {phrase_limit} c."))
            while self.running:
                try:
                    audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
                    text = recognizer.recognize_google(audio, language=language).strip()
                    if text:
                        self.output_queue.put(("command", text))
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    self.output_queue.put(("log", "Мовлення не розпізнано. Повторіть трохи чіткіше."))
                except sr.RequestError as e:
                    self.output_queue.put(("error", f"Google Speech Recognition недоступний. Перевірте інтернет. Деталі: {e}"))
                    break
    except Exception as e:
        self.output_queue.put(("error", f"Помилка голосового режиму: {e}"))
    finally:
        self.running = False
        self.output_queue.put(("log", "Голосовий режим зупинено."))
GoogleSpeechWorker.run = _google_worker_run_37

# _open_settings_window_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _open_settings_window_37(self):
    self.sync_settings_from_ui()
    win = tk.Toplevel(self)
    win.title("Налаштування Джарвіса")
    win.geometry("520x640")
    win.configure(bg="#0f172a")
    canvas = tk.Canvas(win, bg="#0f172a", highlightthickness=0)
    scrollbar = ttk.Scrollbar(win, orient="vertical", command=canvas.yview)
    frame = ttk.Frame(canvas, style="Card.TFrame")
    frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0,0), window=frame, anchor="nw", width=490)
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # label() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def label(txt):
        tk.Label(frame, text=txt, bg="#111827", fg="#e5e7eb", font=("Segoe UI", 10, "bold"), wraplength=450, justify="left").pack(anchor="w", padx=16, pady=(12,4))
    # scale_row() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def scale_row(key, title, frm, to, step=1):
        label(title)
        var = tk.DoubleVar(value=float(self.engine.config.get(key, frm)))
        val = tk.Label(frame, text=str(var.get()), bg="#111827", fg="#93c5fd")
        val.pack(anchor="w", padx=16)
        sc = ttk.Scale(frame, from_=frm, to=to, orient="horizontal", variable=var, command=lambda _=None: val.config(text=str(round(var.get(),2))))
        sc.pack(fill="x", padx=16, pady=(0,4))
        return var

    mouse_var = scale_row("mouse_sensitivity", "Чутливість миші: скільки пікселів рухати без числа в команді", 20, 900)
    scroll_var = scale_row("scroll_amount", "Прокрутка: скільки кроків вниз/вгору без числа в команді", 1, 30)
    pause_var = scale_row("voice_pause_threshold", "Пауза після мови: більше = Джарвіс довше чекає, поки ви договорите", 0.5, 3.0)
    phrase_var = scale_row("voice_phrase_time_limit_seconds", "Максимальна довжина однієї голосової команди, секунд", 4, 25)

    label("Швидкість української озвучки")
    rate_var = tk.StringVar(value=str(self.engine.config.get("tts_rate", "+0%")))
    ttk.Combobox(frame, textvariable=rate_var, values=["-30%", "-20%", "-10%", "+0%", "+10%", "+20%", "+30%"], state="readonly").pack(fill="x", padx=16, pady=(0,6))

    dict_var = tk.BooleanVar(value=bool(self.engine.config.get("dictation_after_open", True)))
    ttk.Checkbutton(frame, text="Після відкриття блокнота/калькулятора приймати наступну фразу як введення", variable=dict_var).pack(anchor="w", padx=16, pady=8)

    # save() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def save():
        self.engine.config["mouse_sensitivity"] = int(mouse_var.get())
        self.engine.config["scroll_amount"] = int(scroll_var.get())
        self.engine.config["voice_pause_threshold"] = round(float(pause_var.get()), 2)
        self.engine.config["voice_phrase_time_limit_seconds"] = int(phrase_var.get())
        self.engine.config["phrase_time_limit_seconds"] = int(phrase_var.get())
        self.engine.config["tts_rate"] = rate_var.get()
        self.engine.config["dictation_after_open"] = bool(dict_var.get())
        self.engine.save_config()
        self.add_log("Налаштування збережено. Якщо змінювали паузу голосу — перезапустіть авто-голос.")
        self.engine.speak("Налаштування збережено.")
    ttk.Button(frame, text="Зберегти налаштування", command=save).pack(fill="x", padx=16, pady=12)

    # scan() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def scan():
        self.add_log("Починаю повне сканування комп'ютера. Це може зайняти до хвилини…")
        # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def worker():
            try:
                idx = AppLauncher.full_scan_computer(self.add_log, max_seconds=60.0)
                self.queue.put(("log_status", f"Сканування завершено. Знайдено {len(idx)} програм/ігор. Тепер можна казати: 'відкрий назва'."))
            except Exception as e:
                self.queue.put(("error", f"Помилка сканування: {e}"))
        threading.Thread(target=worker, daemon=True).start()
    ttk.Button(frame, text="🔎 Сканувати весь ПК: ігри та програми", command=scan).pack(fill="x", padx=16, pady=(4,12))

    label("Підказка")
    tk.Label(frame, text="Приклади: 'відкрий блокнот і напиши привіт', 'відкрий калькулятор', потім '2 плюс 2', 'мишку вниз', 'прокрути вниз 12'.", bg="#111827", fg="#cbd5e1", wraplength=450, justify="left").pack(anchor="w", padx=16, pady=(0,16))

# _scan_computer_button_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _scan_computer_button_37(self):
    self.add_log("Починаю повне сканування ПК…")
    self.set_status("Сканую ПК…")
    # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def worker():
        try:
            idx = AppLauncher.full_scan_computer(self.add_log, max_seconds=60.0)
            self.queue.put(("log_status", f"Готово. Знайдено {len(idx)} програм/ігор. Натисніть 'Знайдені ігри/програми' або скажіть 'відкрий ...'."))
        except Exception as e:
            self.queue.put(("error", f"Помилка сканування: {e}"))
    threading.Thread(target=worker, daemon=True).start()

# _show_installed_apps_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _show_installed_apps_37(self) -> None:
    index = read_json(INSTALLED_INDEX_PATH, {})
    if not index:
        self.add_log("Індекс порожній. Натисніть 'Сканувати ПК' у налаштуваннях.")

        try:
            names = AppLauncher.list_installed_games_and_apps(80)
            for name in names[:80]:
                self.add_log("• " + name)
        except Exception:
            pass
        return
    self.add_log(f"Знайдено в індексі {len(index)} програм/ігор. Перші 120:")
    for item in list(index.values())[:120]:
        self.add_log(f"• {item.get('name')}  →  {item.get('kind')}")
    self.add_log("Скажіть: 'відкрий ' + назва, наприклад 'відкрий Roblox'.")

# _open_config_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _open_config_37(self) -> None:
    _open_settings_window_37(self)

JarvisApp.open_config = _open_config_37
JarvisApp.show_installed_apps = _show_installed_apps_37
JarvisApp.scan_computer = _scan_computer_button_37

_OLD_BUILD_UI_37 = JarvisApp._build_ui
# _build_ui_37() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_37(self):
    _OLD_BUILD_UI_37(self)
    try:
        self.title("ДЖАРВІС 3.7 — голосове керування ПК")
        self.add_log("Версія 3.7: додано повне сканування ПК, налаштування миші/прокрутки/паузи голосу/швидкості озвучки.")
        self.add_log("Натисніть 'Налаштування', там є прокрутка збоку і кнопка 'Сканувати весь ПК'.")
        self.add_log("Після 'відкрий блокнот' можна просто диктувати — Джарвіс буде записувати текст.")
    except Exception:
        pass
JarvisApp._build_ui = _build_ui_37

NUMBER_WORDS_JARVIS40 = {
    "нуль": "0", "ноль": "0", "zero": "0",
    "один": "1", "одна": "1", "раз": "1", "one": "1",
    "два": "2", "дві": "2", "две": "2", "two": "2",
    "три": "3", "three": "3",
    "чотири": "4", "четыре": "4", "four": "4",
    "пять": "5", "пʼять": "5", "п'ять": "5", "пять": "5", "five": "5",
    "шість": "6", "шесть": "6", "six": "6",
    "сім": "7", "семь": "7", "seven": "7",
    "вісім": "8", "восемь": "8", "eight": "8",
    "девять": "9", "девʼять": "9", "дев'ять": "9", "nine": "9",
    "десять": "10", "ten": "10",
}

# _jarvis40_is_plain_input() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis40_is_plain_input(engine, text: str) -> bool:
    """Чи можна сприймати фразу як звичайне введення в блокнот/калькулятор."""
    t = (text or "").strip().lower()
    if not t:
        return False
    stop_words = [
        "стоп диктовка", "стоп диктування", "закінчи диктовку", "заверши диктовку",
        "вийди з режиму вводу", "вийди з режиму введення", "стоп ввод", "стоп введення",
        "stop dictation", "stop input"
    ]
    if any(w in t for w in stop_words):
        engine.set_input_mode(None)
        return False

    if engine.is_command_like(t):
        return False
    return True

# _jarvis40_prepare_calculator_expression() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis40_prepare_calculator_expression(text: str) -> str:
    """Перетворює голосовий приклад у символи для Windows Calculator."""
    t = " " + (text or "").lower().strip() + " "
    replacements = [
        ("плюс", "+"), ("plus", "+"),
        ("мінус", "-"), ("минус", "-"), ("minus", "-"),
        ("помножити на", "*"), ("помножь на", "*"), ("умножить на", "*"),
        ("помножити", "*"), ("умножить", "*"), ("множить", "*"), ("times", "*"),
        ("поділити на", "/"), ("поделить на", "/"), ("разделить на", "/"),
        ("поділити", "/"), ("поделить", "/"), ("разделить", "/"),
        ("ділити", "/"), ("делить", "/"), ("divide", "/"),
        ("відсотків", "%"), ("процентів", "%"), ("процентов", "%"),
        ("кома", "."), ("запятая", "."),
        ("дорівнює", "="), ("равно", "="),
    ]
    for a, b in replacements:
        t = t.replace(" " + a + " ", " " + b + " ")
    for word, digit in NUMBER_WORDS_JARVIS40.items():
        t = re.sub(rf"\b{re.escape(word)}\b", digit, t)
    t = re.sub(r"[^0-9+\-*/().,%=\s]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()

    t = t.replace(" ", "")
    if t.endswith("="):
        t = t[:-1]
    return t

# _jarvis40_paste_text() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis40_paste_text(content: str, press_enter: bool = False) -> CommandResult:
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
        # import pyperclip — підключає модуль pyperclip для роботи програми.
        import pyperclip
        pyperclip.copy(content)
        pyautogui.hotkey("ctrl", "v")
        if press_enter:
            pyautogui.press("enter")
        return CommandResult(True, f"Так, ввів: {content[:80]}.")
    except Exception as e:
        return CommandResult(False, f"Не можу ввести текст у активне вікно. Перевірте pyautogui/pyperclip. Деталі: {e}")

# _jarvis40_open_notepad() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis40_open_notepad(engine, text_to_write: str = "") -> CommandResult:
    try:
        subprocess.Popen(["notepad.exe"])
        time.sleep(1.0)
        engine.set_input_mode("dictation")
        if text_to_write:
            res = _jarvis40_paste_text(text_to_write + "\n")
            if res.ok:
                return CommandResult(True, f"Так, відкриваю блокнот і записую: {text_to_write[:80]}.")
            return res
        return CommandResult(True, "Так, відкриваю блокнот. Тепер просто диктуйте текст — я буду писати в блокноті.")
    except Exception as e:
        return CommandResult(False, f"Не вдалося відкрити блокнот: {e}")

# _jarvis40_open_calculator() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis40_open_calculator(engine) -> CommandResult:
    try:
        subprocess.Popen(["calc.exe"])
        time.sleep(1.2)
        engine.set_input_mode("calculator_input")
        return CommandResult(True, "Так, відкриваю калькулятор. Скажіть приклад, наприклад: два плюс два.")
    except Exception as e:
        return CommandResult(False, f"Не вдалося відкрити калькулятор: {e}")

_OLD_IS_COMMAND_LIKE_JARVIS40 = JarvisEngine.is_command_like
# _is_command_like_jarvis40() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _is_command_like_jarvis40(self, text: str) -> bool:
    t = (text or "").lower().strip()
    if self.input_mode == "calculator_input":

        if any(x in t for x in ["плюс", "мінус", "минус", "помнож", "умнож", "поділ", "подел", "раздел", "+", "-", "*", "/"]):
            return False
        if re.fullmatch(r"[0-9\s+\-*/().,%=]+", t):
            return False
    if self.input_mode == "dictation":

        stop_words = ["стоп диктовка", "стоп диктування", "закінчи диктовку", "заверши диктовку", "стоп введення"]
        if any(w in t for w in stop_words):
            return True
        strong_commands = ["відкрий", "запусти", "клік", "клик", "миша", "мишку", "курсор", "прокрути", "скрол", "спи", "слухай", "завершити"]
        return any(w in t for w in strong_commands)
    return _OLD_IS_COMMAND_LIKE_JARVIS40(self, text)
JarvisEngine.is_command_like = _is_command_like_jarVIS40 if False else _is_command_like_jarvis40

_OLD_CONTINUE_CONTEXT_JARVIS40 = JarvisEngine.continue_context_input
# _continue_context_input_jarvis40() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _continue_context_input_jarvis40(self, text: str) -> Optional[CommandResult]:
    if not self.input_mode or time.time() > self.input_expires:
        self.input_mode = None
        return None

    t = (text or "").strip()
    low = t.lower()
    if any(w in low for w in ["стоп диктовка", "стоп диктування", "закінчи диктовку", "заверши диктовку", "стоп введення", "стоп ввод"]):
        self.set_input_mode(None)
        return CommandResult(True, "Режим введення вимкнено.")

    if self.input_mode == "calculator_input":
        if not _jarvis40_is_plain_input(self, t):
            return None
        expr = _jarvis40_prepare_calculator_expression(t)
        if not expr:
            return CommandResult(False, "Я не зрозумів приклад для калькулятора. Скажіть, наприклад: 5 плюс 2.")
        res = _jarvis40_paste_text(expr, press_enter=True)
        if res.ok:
            self.set_input_mode("calculator_input")
            return CommandResult(True, f"Так, вводжу в калькулятор: {expr}.")
        return res

    if self.input_mode == "dictation":
        if not _jarvis40_is_plain_input(self, t):
            return None
        res = _jarvis40_paste_text(t + "\n")
        if res.ok:
            self.set_input_mode("dictation")
            return CommandResult(True, f"Так, записую в блокнот: {t[:80]}.")
        return res

    return _OLD_CONTINUE_CONTEXT_JARVIS40(self, text)
JarvisEngine.continue_context_input = _continue_context_input_jarvis40

_OLD_EXECUTE_INNER_JARVIS40 = JarvisEngine._execute_inner
# _execute_inner_jarvis40() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_jarvis40(self, raw_text: str, text: str) -> CommandResult:

    if self.input_mode in ["dictation", "calculator_input"] and time.time() <= self.input_expires:
        ctx = self.continue_context_input(text)
        if ctx:
            return ctx

    simple_calc = ["калькулятор", "calculator", "відкрий калькулятор", "запусти калькулятор"]
    simple_note = ["блокнот", "notepad", "нотатник", "відкрий блокнот", "запусти блокнот"]
    if text in simple_calc:
        return _jarvis40_open_calculator(self)
    if text in simple_note:
        return _jarvis40_open_notepad(self)

    if any(text.startswith(x) for x in ["відкрий блокнот", "запусти блокнот", "відкрий нотатник", "запусти нотатник"]):
        m = re.search(r"(?:і|и)\s+(?:напиши|запиши|введи|надрукуй)\s+(.+)$", text)
        return _jarvis40_open_notepad(self, m.group(1).strip() if m else "")
    if any(text.startswith(x) for x in ["відкрий калькулятор", "запусти калькулятор"]):
        return _jarvis40_open_calculator(self)

    return _OLD_EXECUTE_INNER_JARVIS40(self, raw_text, text)
JarvisEngine._execute_inner = _execute_inner_jarvis40

_OLD_TRY_OPEN_APP_JARVIS40 = JarvisEngine.try_open_app
# _try_open_app_jarvis40() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_open_app_jarvis40(self, text: str) -> Optional[CommandResult]:
    t = (text or "").strip().lower()
    if any(t.startswith(x) for x in ["відкрий калькулятор", "запусти калькулятор", "open calculator", "открыть калькулятор"]):
        return _jarvis40_open_calculator(self)
    if any(t.startswith(x) for x in ["відкрий блокнот", "запусти блокнот", "open notepad", "открыть блокнот"]):
        m = re.search(r"(?:і|и)\s+(?:напиши|запиши|введи|надрукуй|напечатай)\s+(.+)$", t)
        return _jarvis40_open_notepad(self, m.group(1).strip() if m else "")
    return _OLD_TRY_OPEN_APP_JARVIS40(self, text)
JarvisEngine.try_open_app = _try_open_app_jarvis40

@classmethod
# _full_scan_computer_jarvis40() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _full_scan_computer_jarvis40(cls, log: Optional[Callable[[str], None]] = None, max_seconds: float = 360.0) -> dict:
    started = time.time()

    max_seconds = max(float(max_seconds or 0), 300.0)
    index = {}

    # logmsg() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def logmsg(msg):
        if log:
            try:
                log(msg)
            except Exception:
                pass

    logmsg("Починаю ГЛИБОКЕ сканування всіх доступних дисків. Це може тривати кілька хвилин…")

    try:
        for base in cls.start_menu_dirs():
            if not base.exists():
                continue
            for ext in ("*.lnk", "*.url", "*.exe"):
                for item in base.rglob(ext):
                    _index_add_37(index, item.stem, str(item), "shortcut")
    except Exception as e:
        logmsg(f"Меню Пуск частково пропущено: {e}")

    try:
        for lib in cls.steam_library_dirs():
            steamapps = lib / "steamapps"
            if not steamapps.exists():
                continue
            for manifest in steamapps.glob("appmanifest_*.acf"):
                txt = manifest.read_text(encoding="utf-8", errors="ignore")
                appid = re.search(r'"appid"\s+"(\d+)"', txt)
                name = re.search(r'"name"\s+"([^\"]+)"', txt)
                if appid and name:
                    _index_add_37(index, name.group(1), f"steam://rungameid/{appid.group(1)}", "steam")
    except Exception as e:
        logmsg(f"Steam-сканування частково пропущено: {e}")

    drives = []
    if platform.system().lower() == "windows":
        for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            root = Path(f"{letter}:\\")
            if root.exists():
                drives.append(root)
    else:
        drives = [Path.home()]

    ignore_parts = {
        "$recycle.bin", "system volume information", "windows", "winsxs", "temp", "tmp",
        "cache", "caches", "node_modules", "__pycache__", ".git", "drivers",
        "appdata\\local\\packages", "appdata\\local\\temp", "programdata\\package cache"
    }
    good_names = ["launcher", "client", "game", "start", "play", "bootstrapper"]

    for drive in drives:
        if time.time() - started > max_seconds:
            logmsg("Час глибокого сканування вичерпано. Збережено все, що вже знайдено.")
            break
        logmsg(f"Сканую диск {drive} …")
        try:
            for dirpath, dirnames, filenames in os.walk(drive):
                if time.time() - started > max_seconds:
                    break
                low_dir = dirpath.lower()

                if any(part in low_dir for part in ignore_parts):
                    dirnames[:] = []
                    continue
                try:
                    rel_depth = len(Path(dirpath).parts) - len(drive.parts)
                except Exception:
                    rel_depth = 0
                if rel_depth > 8:
                    dirnames[:] = []
                    continue
                for fn in filenames:
                    low_fn = fn.lower()
                    if not (low_fn.endswith(".exe") or low_fn.endswith(".lnk") or low_fn.endswith(".url")):
                        continue
                    path = Path(dirpath) / fn
                    display = path.stem
                    if display.lower() in good_names and path.parent.name:
                        display = path.parent.name
                    kind = "exe" if low_fn.endswith(".exe") else "shortcut"
                    _index_add_37(index, display, str(path), kind)
        except Exception as e:
            logmsg(f"Диск {drive} частково пропущено: {e}")

    write_json(INSTALLED_INDEX_PATH, index)
    logmsg(f"Глибоке сканування завершено. Знайдено {len(index)} програм/ігор/ярликів.")
    return index
AppLauncher.full_scan_computer = _full_scan_computer_jarvis40

# _scan_computer_button_jarvis40() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _scan_computer_button_jarvis40(self):
    self.add_log("Починаю глибоке сканування всього ПК. Не закривайте програму, поки йде пошук.")
    self.set_status("Глибоко сканую ПК…")
    # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def worker():
        try:
            idx = AppLauncher.full_scan_computer(self.add_log, max_seconds=360.0)
            self.queue.put(("log_status", f"Готово. Знайдено {len(idx)} програм/ігор/ярликів. Тепер можна казати: 'відкрий назва'."))
        except Exception as e:
            self.queue.put(("error", f"Помилка глибокого сканування: {e}"))
    threading.Thread(target=worker, daemon=True).start()
JarvisApp.scan_computer = _scan_computer_button_jarvis40

_OLD_BUILD_UI_JARVIS40 = JarvisApp._build_ui
# _build_ui_jarvis40() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_jarvis40(self):
    _OLD_BUILD_UI_JARVIS40(self)
    try:

        for child in self.winfo_children():
            for sub in child.winfo_children():

                if isinstance(sub, ttk.Frame):
                    buttons = [w for w in sub.winfo_children() if isinstance(w, ttk.Button)]
                    if len(buttons) >= 8:
                        ttk.Button(sub, text="🔍 Глибоке сканування всього ПК", command=self.scan_computer).pack(fill="x", padx=14, pady=3)
                        raise StopIteration
    except StopIteration:
        pass
    except Exception:
        pass
    try:
        self.title("ДЖАРВІС")
        self.add_log("калькулятор і блокнот тепер мають режим прямого голосового введення.")
        self.add_log("Команда 'калькулятор' → скажіть 'два плюс два' → приклад вводиться в Windows Calculator, не в Ollama.")
        self.add_log("Команда 'блокнот' → наступні фрази друкуються в Notepad. Для виходу скажіть: 'стоп диктування'.")
        self.add_log("Додана кнопка 'Глибоке сканування всього ПК' для пошуку програм/ігор по дисках.")
    except Exception:
        pass
JarvisApp._build_ui = _build_ui_jarvis40

# _jarvis41_build_style() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis41_build_style(self) -> None:
    style = ttk.Style(self)
    try:
        style.theme_use("clam")
    except Exception:
        pass

    self.COLORS = {
        "bg": "#050816",
        "panel": "#0b1224",
        "panel2": "#101a32",
        "card": "#0f1b33",
        "line": "#1e3a5f",
        "accent": "#00d9ff",
        "accent2": "#38bdf8",
        "text": "#e5f6ff",
        "muted": "#8aa7bd",
        "good": "#38f8a4",
        "warn": "#fbbf24",
    }

    style.configure("Jarvis.TFrame", background=self.COLORS["bg"])
    style.configure("Panel.TFrame", background=self.COLORS["panel"])
    style.configure("Card.TFrame", background=self.COLORS["card"])
    style.configure("TLabel", background=self.COLORS["bg"], foreground=self.COLORS["text"], font=("Segoe UI", 10))
    style.configure("Panel.TLabel", background=self.COLORS["panel"], foreground=self.COLORS["text"], font=("Segoe UI", 10))
    style.configure("Muted.TLabel", background=self.COLORS["bg"], foreground=self.COLORS["muted"], font=("Segoe UI", 10))
    style.configure("Title.TLabel", background=self.COLORS["bg"], foreground=self.COLORS["text"], font=("Segoe UI", 28, "bold"))
    style.configure("Hero.TLabel", background=self.COLORS["card"], foreground=self.COLORS["text"], font=("Segoe UI", 22, "bold"))
    style.configure("Small.TLabel", background=self.COLORS["card"], foreground=self.COLORS["muted"], font=("Segoe UI", 10))
    style.configure("Status.TLabel", background=self.COLORS["panel2"], foreground=self.COLORS["good"], font=("Segoe UI", 10, "bold"))

    style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(10, 8), background=self.COLORS["panel2"], foreground=self.COLORS["text"], borderwidth=0)
    style.map("TButton", background=[("active", "#13284a")], foreground=[("active", "#ffffff")])
    style.configure("Accent.TButton", background="#0284c7", foreground="white", padding=(12, 9))
    style.map("Accent.TButton", background=[("active", "#0ea5e9")])
    style.configure("Danger.TButton", background="#7f1d1d", foreground="white", padding=(12, 9))
    style.map("Danger.TButton", background=[("active", "#b91c1c")])
    style.configure("Side.TButton", background=self.COLORS["panel"], foreground=self.COLORS["text"], padding=(12, 10), anchor="w")
    style.map("Side.TButton", background=[("active", "#10244a")])

    style.configure("TCheckbutton", background=self.COLORS["card"], foreground=self.COLORS["text"], font=("Segoe UI", 10))
    style.configure("TCombobox", fieldbackground="#101827", background="#101827", foreground="white")
    style.configure("TNotebook", background=self.COLORS["bg"], borderwidth=0)
    style.configure("TNotebook.Tab", background=self.COLORS["panel"], foreground=self.COLORS["muted"], padding=(14, 8), font=("Segoe UI", 10, "bold"))
    style.map("TNotebook.Tab", background=[("selected", self.COLORS["card"])], foreground=[("selected", self.COLORS["accent"])])

# _jarvis41_make_sidebar_button() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis41_make_sidebar_button(self, parent, text, command):
    btn = ttk.Button(parent, text=text, command=command, style="Side.TButton")
    btn.pack(fill="x", padx=14, pady=4)
    return btn

# _jarvis41_draw_hud() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis41_draw_hud(self, canvas: tk.Canvas) -> None:
    canvas.delete("all")
    w = max(canvas.winfo_width(), 360)
    h = max(canvas.winfo_height(), 300)
    cx, cy = w // 2, h // 2 - 8

    for i in range(0, w, 34):
        canvas.create_line(i, 0, i + 80, h, fill="#071329", width=1)
    for y in range(20, h, 44):
        canvas.create_line(0, y, w, y, fill="#071329", width=1)

    radii = [122, 98, 72, 46]
    colors = ["#006a88", "#00a9d6", "#38dfff", "#b5f7ff"]
    for r, col in zip(radii, colors):
        canvas.create_oval(cx-r, cy-r, cx+r, cy+r, outline=col, width=2)
    for a in range(0, 360, 20):
        # import math — підключає модуль math для роботи програми.
        import math
        r1, r2 = 104, 116
        x1 = cx + r1 * math.cos(math.radians(a))
        y1 = cy + r1 * math.sin(math.radians(a))
        x2 = cx + r2 * math.cos(math.radians(a))
        y2 = cy + r2 * math.sin(math.radians(a))
        canvas.create_line(x1, y1, x2, y2, fill="#38dfff", width=1)

    canvas.create_oval(cx-62, cy-52, cx+62, cy+52, fill="#0b1728", outline="#5eeaff", width=3)
    canvas.create_oval(cx-35, cy-16, cx-12, cy+7, fill="#00d9ff", outline="#b5f7ff", width=2)
    canvas.create_oval(cx+12, cy-16, cx+35, cy+7, fill="#00d9ff", outline="#b5f7ff", width=2)
    canvas.create_arc(cx-28, cy+5, cx+28, cy+35, start=200, extent=140, outline="#8ff7ff", width=2, style="arc")
    canvas.create_rectangle(cx-22, cy+56, cx+22, cy+82, fill="#0b1728", outline="#38dfff", width=2)
    canvas.create_polygon(cx-74, cy+82, cx+74, cy+82, cx+105, cy+145, cx-105, cy+145, fill="#0b1728", outline="#38dfff")
    canvas.create_polygon(cx-22, cy+96, cx+22, cy+96, cx, cy+125, fill="#00d9ff", outline="#b5f7ff")
    canvas.create_text(cx, h-56, text="ДЖАРВІС", fill="#dffbff", font=("Segoe UI", 27, "bold"))
    canvas.create_text(cx, h-25, text="голосовий AI-помічник", fill="#7dd3fc", font=("Segoe UI", 12, "bold"))

# _jarvis41_build_ui() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis41_build_ui(self) -> None:

    self.title("ДЖАРВІС 4.1 — голосовий AI-помічник")
    self.geometry("1280x780")
    self.minsize(1120, 680)
    self.configure(bg=self.COLORS["bg"])

    top = tk.Frame(self, bg=self.COLORS["bg"])
    top.pack(fill="x", padx=22, pady=(16, 10))

    title_block = tk.Frame(top, bg=self.COLORS["bg"])
    title_block.pack(side="left")
    tk.Label(title_block, text="ДЖАРВІС", bg=self.COLORS["bg"], fg=self.COLORS["text"], font=("Segoe UI", 30, "bold")).pack(anchor="w")
    tk.Label(title_block, text="Дипломна система голосового управління комп’ютером", bg=self.COLORS["bg"], fg=self.COLORS["accent2"], font=("Segoe UI", 11)).pack(anchor="w")

    self.status_var = tk.StringVar(value="Система готова")
    status_box = tk.Frame(top, bg=self.COLORS["panel2"], highlightbackground=self.COLORS["line"], highlightthickness=1)
    status_box.pack(side="right", padx=(10, 0), ipadx=14, ipady=9)
    tk.Label(status_box, text="● STATUS", bg=self.COLORS["panel2"], fg=self.COLORS["good"], font=("Segoe UI", 9, "bold")).pack(anchor="e")
    tk.Label(status_box, textvariable=self.status_var, bg=self.COLORS["panel2"], fg=self.COLORS["text"], font=("Segoe UI", 10), wraplength=360, justify="right").pack(anchor="e")

    shell = tk.Frame(self, bg=self.COLORS["bg"])
    shell.pack(fill="both", expand=True, padx=22, pady=(0, 18))

    sidebar = tk.Frame(shell, bg=self.COLORS["panel"], width=245, highlightbackground=self.COLORS["line"], highlightthickness=1)
    sidebar.pack(side="left", fill="y", padx=(0, 14))
    sidebar.pack_propagate(False)

    tk.Label(sidebar, text="AI CONTROL", bg=self.COLORS["panel"], fg=self.COLORS["accent"], font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=16, pady=(18, 12))
    _jarvis41_make_sidebar_button(self, sidebar, "▶ Запустити голос", self.start_voice)
    _jarvis41_make_sidebar_button(self, sidebar, "■ Зупинити голос", self.stop_voice)
    _jarvis41_make_sidebar_button(self, sidebar, "🤖 Запитати AI", self.ask_ai_dialog)
    _jarvis41_make_sidebar_button(self, sidebar, "Що на екрані", lambda: self.quick("що на екрані"))
    _jarvis41_make_sidebar_button(self, sidebar, "🔍 Глибоке сканування ПК", self.scan_computer)

    tk.Frame(sidebar, bg=self.COLORS["line"], height=1).pack(fill="x", padx=14, pady=14)
    tk.Label(sidebar, text="ШВИДКИЙ ЗАПУСК", bg=self.COLORS["panel"], fg=self.COLORS["muted"], font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=16, pady=(0, 6))
    _jarvis41_make_sidebar_button(self, sidebar, "🌐 Google", lambda: self.quick("відкрий google"))
    _jarvis41_make_sidebar_button(self, sidebar, "▶ YouTube", lambda: self.quick("відкрий ютуб"))
    _jarvis41_make_sidebar_button(self, sidebar, "Калькулятор", lambda: self.quick("калькулятор"))
    _jarvis41_make_sidebar_button(self, sidebar, "📝 Блокнот", lambda: self.quick("блокнот"))
    _jarvis41_make_sidebar_button(self, sidebar, "🎮 Steam", lambda: self.quick("відкрий steam"))
    _jarvis41_make_sidebar_button(self, sidebar, "💬 Discord", lambda: self.quick("відкрий discord"))

    tk.Label(sidebar, text="Джарвіс", bg=self.COLORS["panel"], fg=self.COLORS["muted"], font=("Segoe UI", 9), justify="left").pack(side="bottom", anchor="w", padx=16, pady=18)

    content = tk.Frame(shell, bg=self.COLORS["bg"])
    content.pack(side="left", fill="both", expand=True)

    hero = tk.Frame(content, bg=self.COLORS["card"], highlightbackground=self.COLORS["line"], highlightthickness=1)
    hero.pack(fill="x", pady=(0, 14))

    hero_left = tk.Frame(hero, bg=self.COLORS["card"])
    hero_left.pack(side="left", fill="both", expand=True, padx=22, pady=18)

    tk.Label(hero_left, text="Ваш голосовий AI-помічник", bg=self.COLORS["card"], fg=self.COLORS["text"], font=("Segoe UI", 24, "bold")).pack(anchor="w")
    tk.Label(hero_left, text="Відкриває програми, вводить текст у блокнот, рахує у калькуляторі, керує мишею та відповідає через Ollama.", bg=self.COLORS["card"], fg=self.COLORS["muted"], font=("Segoe UI", 11), wraplength=610, justify="left").pack(anchor="w", pady=(5, 14))

    self.command_var = tk.StringVar()
    input_row = tk.Frame(hero_left, bg=self.COLORS["card"])
    input_row.pack(fill="x", pady=(4, 10))
    self.command_entry = tk.Entry(input_row, textvariable=self.command_var, bg="#07111f", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 13), highlightbackground="#155e75", highlightthickness=1)
    self.command_entry.pack(side="left", fill="x", expand=True, ipady=11)
    self.command_entry.bind("<Return>", lambda event: self.run_command())
    ttk.Button(input_row, text="Виконати", command=self.run_command, style="Accent.TButton").pack(side="left", padx=(10, 0))

    action_row = tk.Frame(hero_left, bg=self.COLORS["card"])
    action_row.pack(fill="x")
    ttk.Button(action_row, text="Слухати", command=self.start_voice, style="Accent.TButton").pack(side="left", padx=(0, 8))
    ttk.Button(action_row, text="🛑 Стоп", command=self.stop_voice, style="Danger.TButton").pack(side="left", padx=(0, 8))
    ttk.Button(action_row, text="🧪 Приклади команд", command=self.show_help).pack(side="left", padx=(0, 8))
    ttk.Button(action_row, text="🎲 Знайдені програми", command=self.show_installed_apps).pack(side="left")

    hero_right = tk.Frame(hero, bg=self.COLORS["card"], width=390)
    hero_right.pack(side="right", fill="both", padx=(0, 16), pady=16)
    hero_right.pack_propagate(False)

    logo_path = BASE_DIR / "jarvis_logo.png"
    self.logo_photo = None
    if logo_path.exists():
        try:
            # from PIL import Image, ImageTk — підключає потрібні класи або функції з бібліотеки.
            from PIL import Image, ImageTk
            img = Image.open(logo_path)
            img.thumbnail((360, 260))
            self.logo_photo = ImageTk.PhotoImage(img)
            logo_label = tk.Label(hero_right, image=self.logo_photo, bg=self.COLORS["card"])
            logo_label.pack(expand=True)
        except Exception:
            self.logo_canvas = tk.Canvas(hero_right, bg="#050816", highlightthickness=0)
            self.logo_canvas.pack(fill="both", expand=True)
            self.logo_canvas.bind("<Configure>", lambda e: _jarvis41_draw_hud(self, self.logo_canvas))
    else:
        self.logo_canvas = tk.Canvas(hero_right, bg="#050816", highlightthickness=0)
        self.logo_canvas.pack(fill="both", expand=True)
        self.logo_canvas.bind("<Configure>", lambda e: _jarvis41_draw_hud(self, self.logo_canvas))

    self.notebook = ttk.Notebook(content)
    self.notebook.pack(fill="both", expand=True)

    tab_log = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(tab_log, text="Журнал")
    self.log_box = tk.Text(tab_log, bg="#030712", fg="#d7efff", insertbackground="white", relief="flat", font=("Consolas", 10), wrap="word", highlightbackground=self.COLORS["line"], highlightthickness=1)
    self.log_box.pack(fill="both", expand=True, padx=14, pady=14)

    tab_commands = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(tab_commands, text="Команди")
    tk.Label(tab_commands, text="Голосові команди для демонстрації", bg=self.COLORS["card"], fg=self.COLORS["text"], font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=16, pady=(16, 8))
    examples = [
        ("відкрий YouTube", "Відкриває YouTube у браузері"),
        ("калькулятор → два плюс два", "Вводить приклад прямо у Windows Calculator"),
        ("блокнот → текст", "Друкує продиктований текст у Notepad"),
        ("прокрути вниз", "Керує сторінкою або вікном"),
        ("мишку вправо 400", "Рухає курсор"),
        ("що на екрані", "Створює скріншот екрана"),
    ]
    for cmd, desc in examples:
        row = tk.Frame(tab_commands, bg=self.COLORS["panel2"], highlightbackground=self.COLORS["line"], highlightthickness=1)
        row.pack(fill="x", padx=16, pady=5)
        tk.Label(row, text=cmd, bg=self.COLORS["panel2"], fg=self.COLORS["accent"], font=("Segoe UI", 11, "bold"), width=28, anchor="w").pack(side="left", padx=12, pady=10)
        tk.Label(row, text=desc, bg=self.COLORS["panel2"], fg=self.COLORS["text"], font=("Segoe UI", 10), anchor="w").pack(side="left", fill="x", expand=True, padx=8)

    tab_settings = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(tab_settings, text="Налаштування")
    form = tk.Frame(tab_settings, bg=self.COLORS["card"])
    form.pack(fill="x", padx=18, pady=18)

    tk.Label(form, text="Основний браузер", bg=self.COLORS["card"], fg=self.COLORS["text"], font=("Segoe UI", 11, "bold")).grid(row=0, column=0, sticky="w", pady=6)
    self.browser_var = tk.StringVar(value=self.engine.config.get("preferred_browser", "Opera GX"))
    ttk.Combobox(form, textvariable=self.browser_var, values=["Opera GX", "Chrome", "Edge", "Firefox", "Brave"], state="readonly", font=("Segoe UI", 10), width=28).grid(row=0, column=1, sticky="w", padx=14, pady=6)

    tk.Label(form, text="Модель Ollama", bg=self.COLORS["card"], fg=self.COLORS["text"], font=("Segoe UI", 11, "bold")).grid(row=1, column=0, sticky="w", pady=6)
    self.model_var = tk.StringVar(value=self.engine.config.get("ollama_model", "gemma3:1b"))
    tk.Entry(form, textvariable=self.model_var, bg="#07111f", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 10), width=32).grid(row=1, column=1, sticky="w", padx=14, pady=6, ipady=6)

    self.speak_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_enabled", True)))
    ttk.Checkbutton(form, text="Озвучувати короткі відповіді", variable=self.speak_var, command=self.sync_settings_from_ui).grid(row=2, column=0, columnspan=2, sticky="w", pady=(14, 4))
    self.speak_ai_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_ai_answers", False)))
    ttk.Checkbutton(form, text="Озвучувати довгі AI-відповіді", variable=self.speak_ai_var, command=self.sync_settings_from_ui).grid(row=3, column=0, columnspan=2, sticky="w", pady=4)

    ttk.Button(form, text="Перевірити Ollama", command=self.check_ollama_button, style="Accent.TButton").grid(row=4, column=0, sticky="w", pady=(18, 6))
    ttk.Button(form, text="⚙ Відкрити файл команд", command=self.open_config).grid(row=4, column=1, sticky="w", padx=14, pady=(18, 6))
    ttk.Button(form, text="🔍 Глибоке сканування всього ПК", command=self.scan_computer).grid(row=5, column=0, columnspan=2, sticky="w", pady=6)

    tab_about = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(tab_about, text="Про систему")
    tk.Label(tab_about, text=about_text, bg=self.COLORS["card"], fg=self.COLORS["text"], font=("Segoe UI", 12), justify="left", wraplength=920).pack(anchor="nw", padx=20, pady=20)

    footer = tk.Frame(self, bg=self.COLORS["bg"])
    footer.pack(fill="x", padx=22, pady=(0, 12))
    tk.Label(footer, text="красивий інтерфейс + калькулятор/блокнот без зайвого Ollama + глибоке сканування ПК", bg=self.COLORS["bg"], fg=self.COLORS["muted"], font=("Segoe UI", 9)).pack(anchor="w")

    self.add_log("Система Джарвіс запущена.")
    self.add_log("Інтерфейс оновлено: темна AI-тема, бокове меню, HUD-панель, вкладки і статус системи.")
    self.add_log("Калькулятор: скажіть 'калькулятор', потім приклад — він буде введений у Windows Calculator.")
    self.add_log("Блокнот: скажіть 'блокнот', потім диктуйте текст. Для завершення: 'стоп диктування'.")
    self.add_log("Для красивої картинки покладіть файл jarvis_logo.png в одну папку з цим кодом.")

JarvisApp._build_style = _jarvis41_build_style
JarvisApp._build_ui = _jarvis41_build_ui

_OLD_LOAD_CONFIG_42 = JarvisEngine.load_config
# _load_config_42() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _load_config_42(self) -> Dict:
    cfg = _OLD_LOAD_CONFIG_42(self)
    for k, v in {
        "confidence_threshold": 0.50,
        "voice_timeout_seconds": 7,
        "phrase_time_limit_seconds": 14,
        "pause_threshold": 1.55,
        "non_speaking_duration": 0.65,
        "tts_start_delay_seconds": 0.55,
        "mouse_step_x": 260,
        "mouse_step_y": 220,
        "mouse_duration": 0.12,
        "scroll_down_amount": 8,
        "scroll_up_amount": 8,
        "auto_learning_enabled": True,
    }.items():
        cfg.setdefault(k, v)
    return cfg
JarvisEngine.load_config = _load_config_42

# _speech_run_42() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _speech_run_42(self) -> None:
    try:
        # import speech_recognition as sr — підключає модуль speech_recognition для роботи програми.
        import speech_recognition as sr
    except Exception as e:
        self.output_queue.put(("error", f"Не встановлено SpeechRecognition/PyAudio: {e}"))
        self.running = False
        return
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True
    try:
        recognizer.pause_threshold = float(self.engine.config.get("pause_threshold", 1.55))
        recognizer.non_speaking_duration = float(self.engine.config.get("non_speaking_duration", 0.65))
    except Exception:
        pass
    language = self.engine.config.get("speech_language", "uk-UA")
    timeout = int(self.engine.config.get("voice_timeout_seconds", 7))
    phrase_limit = int(self.engine.config.get("phrase_time_limit_seconds", 14))
    try:
        with sr.Microphone() as source:
            self.output_queue.put(("log", "Калібрування мікрофона… говоріть спокійно, Джарвіс зачекає довшу паузу."))
            recognizer.adjust_for_ambient_noise(source, duration=1.0)
            self.output_queue.put(("log", "Голосовий режим запущено. Фразу можна говорити повільніше, пауза збільшена."))
            while self.running:
                try:
                    audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
                    text = recognizer.recognize_google(audio, language=language).strip()
                    if text:
                        self.output_queue.put(("command", text))
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    self.output_queue.put(("log", "Мовлення не розпізнано. Повторіть чіткіше або довшою фразою."))
                except sr.RequestError as e:
                    self.output_queue.put(("error", f"Google Speech Recognition недоступний. Перевірте інтернет. Деталі: {e}"))
                    break
    except Exception as e:
        self.output_queue.put(("error", f"Помилка голосового режиму: {e}"))
    finally:
        self.running = False
        self.output_queue.put(("log", "Голосовий режим зупинено."))
GoogleSpeechWorker._run = _speech_run_42

_OLD_SPEAK_42 = JarvisEngine.speak
# _speak_42() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _speak_42(self, text: str, force: bool = False) -> None:
    try:
        delay = float(self.config.get("tts_start_delay_seconds", 0.55))
    except Exception:
        delay = 0.55
    if delay > 0:
        time.sleep(min(3.0, max(0.0, delay)))
    return _OLD_SPEAK_42(self, text, force=force)
JarvisEngine.speak = _speak_42

_OLD_NORMALIZE_42 = JarvisEngine.normalize
# _normalize_42() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _normalize_42(self, text: str) -> str:
    text = _OLD_NORMALIZE_42(self, text)
    replacements = {
        "джервис": "джарвіс", "джарвес": "джарвіс", "jarvis": "джарвіс",
        "ютюб": "ютуб", "ютубе": "ютуб", "ю туб": "ютуб",
        "гугле": "google", "гугл": "google", "google chrome": "chrome",
        "калькулятар": "калькулятор", "калкулятор": "калькулятор", "калькулатор": "калькулятор",
        "блакнот": "блокнот", "блокнотт": "блокнот", "нотатник": "блокнот",
        "мишку": "миша", "мышку": "миша", "мышка": "миша", "курсор": "миша",
        "в право": "вправо", "на право": "вправо", "право": "вправо",
        "в лево": "вліво", "на лево": "вліво", "лево": "вліво", "влево": "вліво",
        "в верх": "вгору", "наверх": "вгору", "вверх": "вгору",
        "скролл": "скрол", "прокрути": "скрол", "листай": "скрол",
        "зделай": "зроби", "сделай": "зроби", "громче": "гучніше", "тише": "тихіше",
    }
    for a, b in replacements.items():
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()
JarvisEngine.normalize = _normalize_42

# _try_mouse_42() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_mouse_42(self, text: str) -> Optional[CommandResult]:
    mouse_words = ["миша", "клік", "клик", "клацни", "скрол", "прокрути", "листай"]
    if not any(x in text for x in mouse_words + ["вправо", "вліво", "вниз", "вгору"]):
        return None
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
    except Exception:
        return CommandResult(False, "Для керування мишею потрібно встановити pyautogui.")
    nums = re.findall(r"\d+", text)
    try:
        step_x = int(self.config.get("mouse_step_x", 260))
        step_y = int(self.config.get("mouse_step_y", 220))
        duration = float(self.config.get("mouse_duration", 0.12))
        scroll_down = int(self.config.get("scroll_down_amount", 8))
        scroll_up = int(self.config.get("scroll_up_amount", 8))
    except Exception:
        step_x, step_y, duration, scroll_down, scroll_up = 260, 220, 0.12, 8, 8
    if any(x in text for x in ["подвійний клік", "двойной клик", "два кліки"]):
        pyautogui.doubleClick(); return CommandResult(True, "Виконую подвійний клік.")
    if any(x in text for x in ["клік", "клик", "клацни", "натисни"]):
        pyautogui.click(); return CommandResult(True, "Натискаю мишкою.")
    if any(x in text for x in ["скрол", "прокрути", "листай"]):
        custom = int(nums[0]) if nums else None
        if "вгору" in text:
            steps = min(80, max(1, custom if custom else scroll_up))
            pyautogui.scroll(steps); return CommandResult(True, f"Прокручую вгору на {steps}.")
        steps = min(80, max(1, custom if custom else scroll_down))
        pyautogui.scroll(-steps); return CommandResult(True, f"Прокручую вниз на {steps}.")
    if "вліво" in text:
        amount = min(2500, max(5, int(nums[0]) if nums else step_x))
        pyautogui.moveRel(-amount, 0, duration=duration); return CommandResult(True, f"Рухаю мишку вліво на {amount}.")
    if "вправо" in text:
        amount = min(2500, max(5, int(nums[0]) if nums else step_x))
        pyautogui.moveRel(amount, 0, duration=duration); return CommandResult(True, f"Рухаю мишку вправо на {amount}.")
    if "вгору" in text:
        amount = min(2500, max(5, int(nums[0]) if nums else step_y))
        pyautogui.moveRel(0, -amount, duration=duration); return CommandResult(True, f"Рухаю мишку вгору на {amount}.")
    if "вниз" in text:
        amount = min(2500, max(5, int(nums[0]) if nums else step_y))
        pyautogui.moveRel(0, amount, duration=duration); return CommandResult(True, f"Рухаю мишку вниз на {amount}.")
    return None
JarvisEngine.try_mouse = _try_mouse_42

# _j42_label() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j42_label(parent, text, bg, fg, size=10, bold=False):
    return tk.Label(parent, text=text, bg=bg, fg=fg, font=("Segoe UI", size, "bold" if bold else "normal"))

# _j42_scale() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j42_scale(parent, label, var, frm, to, row, bg, fg, cmd=None):
    _j42_label(parent, label, bg, fg, 10, True).grid(row=row, column=0, sticky="w", pady=7)
    sc = tk.Scale(parent, from_=frm, to=to, orient="horizontal", variable=var, bg=bg, fg=fg, troughcolor="#07111f", highlightthickness=0, length=260, command=cmd)
    sc.grid(row=row, column=1, sticky="ew", padx=12, pady=7)
    return sc

# _jarvis42_build_style() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis42_build_style(self) -> None:
    _jarvis41_build_style(self)
    self.COLORS.update({"bg":"#020617", "panel":"#07111f", "card":"#0b1224", "panel2":"#0f1b33", "accent":"#22d3ee", "accent3":"#7c3aed"})

# _jarvis42_add_learning() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis42_add_learning(self):
    phrase = self.learn_phrase_var.get().strip().lower()
    action = self.learn_action_var.get().strip()
    if not phrase or not action:
        messagebox.showwarning("Навчання", "Напишіть фразу і дію, наприклад: дс → discord")
        return

    normalized_action = action
    if not action.startswith("open_") and not action.startswith("http"):
        normalized_action = "open_custom:" + action.lower() if action.lower() in self.engine.learned.get("open_memory", {}) else "open_" + action.lower().replace(" ", "_").replace(".", "_")
    self.engine.learned.setdefault("aliases", {})[phrase] = normalized_action
    write_json(LEARNED_PATH, self.engine.learned)
    self.add_log(f"Самонавчання: фраза '{phrase}' тепер виконує '{normalized_action}'.")
    messagebox.showinfo("Навчання", "Готово. Джарвіс запам'ятав нову фразу.")
JarvisApp.add_learning_alias = _jarvis42_add_learning

# _jarvis42_refresh_learning() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis42_refresh_learning(self):
    try:
        self.learning_box.delete("1.0", "end")
        aliases = self.engine.learned.get("aliases", {})
        successful = self.engine.learned.get("successful_phrases", {})
        self.learning_box.insert("end", "Вивчені псевдоніми:\n")
        for k, v in list(aliases.items())[:120]:
            self.learning_box.insert("end", f"• {k} → {v}\n")
        self.learning_box.insert("end", "\nАвтоматично успішні фрази:\n")
        for k, v in list(successful.items())[-80:]:
            self.learning_box.insert("end", f"• {k} → {v.get('last_result','')}\n")
    except Exception:
        pass
JarvisApp.refresh_learning_tab = _jarvis42_refresh_learning

# _sync_settings_42() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _sync_settings_42(self) -> None:
    try:
        self.engine.config["ollama_model"] = self.model_var.get().strip() or "gemma3:1b"
        self.engine.config["preferred_browser"] = self.browser_var.get().strip() or "Opera GX"
        self.engine.config["speak_enabled"] = bool(self.speak_var.get())
        self.engine.config["speak_ai_answers"] = bool(self.speak_ai_var.get())
        self.engine.config["auto_learning_enabled"] = bool(self.auto_learning_var.get())
        self.engine.config["confidence_threshold"] = float(self.confidence_var.get()) / 100.0
        self.engine.config["voice_timeout_seconds"] = int(self.voice_timeout_var.get())
        self.engine.config["phrase_time_limit_seconds"] = int(self.phrase_limit_var.get())
        self.engine.config["pause_threshold"] = float(self.pause_var.get()) / 10.0
        self.engine.config["tts_start_delay_seconds"] = float(self.tts_delay_var.get()) / 10.0
        self.engine.config["mouse_step_x"] = int(self.mouse_x_var.get())
        self.engine.config["mouse_step_y"] = int(self.mouse_y_var.get())
        self.engine.config["mouse_duration"] = float(self.mouse_duration_var.get()) / 100.0
        self.engine.config["scroll_down_amount"] = int(self.scroll_down_var.get())
        self.engine.config["scroll_up_amount"] = int(self.scroll_up_var.get())
        self.engine.save_config()
    except Exception as e:
        self.add_log(f"Не вдалося зберегти частину налаштувань: {e}")
JarvisApp.sync_settings_from_ui = _sync_settings_42

# _jarvis42_build_ui() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis42_build_ui(self) -> None:
    self.title("ДЖАРВІС 4.2 — AI-помічник для дипломної роботи")
    self.geometry("1280x820")
    self.configure(bg=self.COLORS["bg"])

    top = tk.Frame(self, bg=self.COLORS["panel"], highlightbackground="#12324a", highlightthickness=1)
    top.pack(fill="x", padx=14, pady=(12, 8))
    _j42_label(top, "ДЖАРВІС 4.2", self.COLORS["panel"], "#e0fbff", 20, True).pack(side="left", padx=16, pady=12)
    _j42_label(top, "голосовий AI-помічник • дипломна версія", self.COLORS["panel"], "#7dd3fc", 10).pack(side="left", padx=(0, 18))
    self.status_var = tk.StringVar(value="Система готова")
    tk.Label(top, textvariable=self.status_var, bg="#06202e", fg="#7CFFCB", font=("Segoe UI", 10, "bold"), padx=12, pady=7).pack(side="left", padx=8)
    ttk.Button(top, text="Налаштування", command=lambda: self.notebook.select(self.tab_settings), style="Accent.TButton").pack(side="right", padx=10)
    ttk.Button(top, text="🔍 Сканувати ПК", command=self.scan_computer).pack(side="right", padx=4)
    ttk.Button(top, text="🔎 Ollama", command=self.check_ollama_button).pack(side="right", padx=4)

    main = tk.Frame(self, bg=self.COLORS["bg"])
    main.pack(fill="both", expand=True, padx=14, pady=6)

    left = tk.Frame(main, bg=self.COLORS["card"], width=380, highlightbackground="#164e63", highlightthickness=1)
    left.pack(side="left", fill="y", padx=(0, 10))
    left.pack_propagate(False)
    logo_path = BASE_DIR / "jarvis_logo_4_2.png"
    if not logo_path.exists():
        logo_path = BASE_DIR / "jarvis_logo.png"
    self.logo_photo = None
    try:
        # from PIL import Image, ImageTk — підключає потрібні класи або функції з бібліотеки.
        from PIL import Image, ImageTk
        img = Image.open(logo_path)
        img.thumbnail((350, 245))
        self.logo_photo = ImageTk.PhotoImage(img)
        tk.Label(left, image=self.logo_photo, bg=self.COLORS["card"]).pack(padx=14, pady=(18, 8))
    except Exception:
        self.logo_canvas = tk.Canvas(left, bg="#050816", highlightthickness=0, height=270)
        self.logo_canvas.pack(fill="x", padx=14, pady=(18, 8))
        self.logo_canvas.bind("<Configure>", lambda e: _jarvis41_draw_hud(self, self.logo_canvas))

    _j42_label(left, "Швидкі команди", self.COLORS["card"], "#e5f6ff", 13, True).pack(anchor="w", padx=18, pady=(10, 8))
    for txt, cmd in [
        ("🎙 Почати слухати", self.start_voice), ("🛑 Зупинити", self.stop_voice),
        ("Калькулятор", lambda: self.quick("калькулятор")), ("📝 Блокнот", lambda: self.quick("блокнот")),
        ("🌐 Google", lambda: self.quick("відкрий google")), ("▶ YouTube", lambda: self.quick("відкрий ютуб")),
        ("🖱 Клік", lambda: self.quick("клік")), ("Що на екрані", lambda: self.quick("що на екрані")),
    ]:
        ttk.Button(left, text=txt, command=cmd, style="Side.TButton").pack(fill="x", padx=16, pady=4)
    _j42_label(left, "Порада: якщо Джарвіс щось правильно виконав, він автоматично запам'ятовує успішну фразу.", self.COLORS["card"], "#8aa7bd", 9).pack(side="bottom", fill="x", padx=16, pady=18)

    center = tk.Frame(main, bg=self.COLORS["bg"])
    center.pack(side="left", fill="both", expand=True)
    self.notebook = ttk.Notebook(center)
    self.notebook.pack(fill="both", expand=True)

    self.tab_chat = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(self.tab_chat, text="💬 Чат і журнал")
    self.log_box = tk.Text(self.tab_chat, bg="#020617", fg="#d7efff", insertbackground="white", relief="flat", font=("Consolas", 10), wrap="word", highlightbackground="#155e75", highlightthickness=1)
    self.log_box.pack(fill="both", expand=True, padx=14, pady=14)

    self.tab_commands = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(self.tab_commands, text="🎛 Команди")
    _j42_label(self.tab_commands, "Основні голосові команди", self.COLORS["card"], "#e5f6ff", 16, True).pack(anchor="w", padx=18, pady=(16, 8))
    examples = [
        ("калькулятор → два плюс два", "відкриває калькулятор і вводить приклад саме в калькулятор"),
        ("блокнот → сьогодні я тестую програму", "відкриває блокнот і друкує продиктований текст"),
        ("миша вправо / миша вліво", "рухає курсор, значення змінюються в налаштуваннях"),
        ("скрол вниз / скрол вгору", "прокрутка сторінки, сила змінюється окремо"),
        ("навчи команду дс як discord", "ручне самонавчання псевдонімів"),
        ("відкрий назва програми", "після сканування ПК відкриває знайдені програми"),
    ]
    for cmd, desc in examples:
        row = tk.Frame(self.tab_commands, bg=self.COLORS["panel2"], highlightbackground="#164e63", highlightthickness=1)
        row.pack(fill="x", padx=18, pady=5)
        tk.Label(row, text=cmd, bg=self.COLORS["panel2"], fg="#22d3ee", font=("Segoe UI", 11, "bold"), width=34, anchor="w").pack(side="left", padx=12, pady=10)
        tk.Label(row, text=desc, bg=self.COLORS["panel2"], fg="#d7efff", font=("Segoe UI", 10), anchor="w").pack(side="left", fill="x", expand=True)

    self.tab_settings = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(self.tab_settings, text="Налаштування")
    settings = tk.Frame(self.tab_settings, bg=self.COLORS["card"])
    settings.pack(fill="both", expand=True, padx=18, pady=16)
    settings.columnconfigure(1, weight=1)
    r = 0
    _j42_label(settings, "Голос і розпізнавання", self.COLORS["card"], "#22d3ee", 14, True).grid(row=r, column=0, columnspan=2, sticky="w", pady=(0, 8)); r += 1
    self.voice_timeout_var = tk.IntVar(value=int(self.engine.config.get("voice_timeout_seconds", 7)))
    self.phrase_limit_var = tk.IntVar(value=int(self.engine.config.get("phrase_time_limit_seconds", 14)))
    self.pause_var = tk.IntVar(value=int(float(self.engine.config.get("pause_threshold", 1.55))*10))
    self.tts_delay_var = tk.IntVar(value=int(float(self.engine.config.get("tts_start_delay_seconds", 0.55))*10))
    self.confidence_var = tk.IntVar(value=int(float(self.engine.config.get("confidence_threshold", 0.50))*100))
    _j42_scale(settings, "Чекати початок мовлення, сек", self.voice_timeout_var, 3, 15, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Макс. довжина фрази, сек", self.phrase_limit_var, 6, 25, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Пауза перед завершенням фрази x0.1 сек", self.pause_var, 6, 25, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Затримка перед озвучкою x0.1 сек", self.tts_delay_var, 0, 30, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Чутливість розуміння команд, %", self.confidence_var, 35, 75, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1

    _j42_label(settings, "Миша і прокрутка", self.COLORS["card"], "#22d3ee", 14, True).grid(row=r, column=0, columnspan=2, sticky="w", pady=(18, 8)); r += 1
    self.mouse_x_var = tk.IntVar(value=int(self.engine.config.get("mouse_step_x", 260)))
    self.mouse_y_var = tk.IntVar(value=int(self.engine.config.get("mouse_step_y", 220)))
    self.mouse_duration_var = tk.IntVar(value=int(float(self.engine.config.get("mouse_duration", 0.12))*100))
    self.scroll_down_var = tk.IntVar(value=int(self.engine.config.get("scroll_down_amount", 8)))
    self.scroll_up_var = tk.IntVar(value=int(self.engine.config.get("scroll_up_amount", 8)))
    _j42_scale(settings, "Миша вліво/вправо, px", self.mouse_x_var, 20, 1000, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Миша вгору/вниз, px", self.mouse_y_var, 20, 1000, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Плавність руху миші x0.01 сек", self.mouse_duration_var, 1, 80, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Прокрутка вниз", self.scroll_down_var, 1, 40, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1
    _j42_scale(settings, "Прокрутка вгору", self.scroll_up_var, 1, 40, r, self.COLORS["card"], "#d7efff", lambda e: self.sync_settings_from_ui()); r+=1

    _j42_label(settings, "Система", self.COLORS["card"], "#22d3ee", 14, True).grid(row=r, column=0, columnspan=2, sticky="w", pady=(18, 8)); r += 1
    _j42_label(settings, "Браузер", self.COLORS["card"], "#d7efff", 10, True).grid(row=r, column=0, sticky="w", pady=7)
    self.browser_var = tk.StringVar(value=self.engine.config.get("preferred_browser", "Opera GX"))
    ttk.Combobox(settings, textvariable=self.browser_var, values=["Opera GX", "Chrome", "Edge", "Firefox", "Brave"], state="readonly", width=28).grid(row=r, column=1, sticky="w", padx=12, pady=7); r+=1
    _j42_label(settings, "Модель Ollama", self.COLORS["card"], "#d7efff", 10, True).grid(row=r, column=0, sticky="w", pady=7)
    self.model_var = tk.StringVar(value=self.engine.config.get("ollama_model", "gemma3:1b"))
    tk.Entry(settings, textvariable=self.model_var, bg="#07111f", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 10), width=32).grid(row=r, column=1, sticky="w", padx=12, pady=7, ipady=6); r+=1
    self.speak_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_enabled", True)))
    self.speak_ai_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_ai_answers", False)))
    self.auto_learning_var = tk.BooleanVar(value=bool(self.engine.config.get("auto_learning_enabled", True)))
    ttk.Checkbutton(settings, text="Озвучувати короткі відповіді", variable=self.speak_var, command=self.sync_settings_from_ui).grid(row=r, column=0, columnspan=2, sticky="w", pady=4); r+=1
    ttk.Checkbutton(settings, text="Озвучувати довгі AI-відповіді", variable=self.speak_ai_var, command=self.sync_settings_from_ui).grid(row=r, column=0, columnspan=2, sticky="w", pady=4); r+=1
    ttk.Checkbutton(settings, text="Автоматичне самонавчання успішних фраз", variable=self.auto_learning_var, command=self.sync_settings_from_ui).grid(row=r, column=0, columnspan=2, sticky="w", pady=4); r+=1
    ttk.Button(settings, text="Зберегти налаштування", command=self.sync_settings_from_ui, style="Accent.TButton").grid(row=r, column=0, sticky="w", pady=14)
    ttk.Button(settings, text="🔍 Глибоке сканування ПК", command=self.scan_computer).grid(row=r, column=1, sticky="w", padx=12, pady=14)

    self.tab_learning = tk.Frame(self.notebook, bg=self.COLORS["card"])
    self.notebook.add(self.tab_learning, text="🧠 Самонавчання")
    teach = tk.Frame(self.tab_learning, bg=self.COLORS["card"])
    teach.pack(fill="x", padx=18, pady=16)
    _j42_label(teach, "Ручне навчання команди", self.COLORS["card"], "#e5f6ff", 15, True).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 10))
    self.learn_phrase_var = tk.StringVar()
    self.learn_action_var = tk.StringVar()
    tk.Entry(teach, textvariable=self.learn_phrase_var, bg="#07111f", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 11), width=28).grid(row=1, column=0, ipady=8, padx=(0, 8))
    tk.Label(teach, text="→", bg=self.COLORS["card"], fg="#22d3ee", font=("Segoe UI", 16, "bold")).grid(row=1, column=1)
    tk.Entry(teach, textvariable=self.learn_action_var, bg="#07111f", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 11), width=28).grid(row=1, column=2, ipady=8, padx=8)
    ttk.Button(teach, text="Запам'ятати", command=self.add_learning_alias, style="Accent.TButton").grid(row=1, column=3, padx=8)
    tk.Label(self.tab_learning, text="Приклад: у перше поле 'дс', у друге 'discord'. Або голосом: 'навчи команду дс як discord'.", bg=self.COLORS["card"], fg="#8aa7bd", font=("Segoe UI", 10)).pack(anchor="w", padx=18)
    self.learning_box = tk.Text(self.tab_learning, bg="#020617", fg="#d7efff", insertbackground="white", relief="flat", font=("Consolas", 10), wrap="word", height=16)
    self.learning_box.pack(fill="both", expand=True, padx=18, pady=14)
    ttk.Button(self.tab_learning, text="Оновити список вивченого", command=self.refresh_learning_tab).pack(anchor="w", padx=18, pady=(0, 14))

    bottom = tk.Frame(self, bg=self.COLORS["panel"], highlightbackground="#12324a", highlightthickness=1)
    bottom.pack(fill="x", padx=14, pady=(8, 12))
    self.command_var = tk.StringVar()
    self.command_entry = tk.Entry(bottom, textvariable=self.command_var, bg="#020617", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 13), highlightbackground="#155e75", highlightthickness=1)
    self.command_entry.pack(side="left", fill="x", expand=True, padx=(14, 8), pady=12, ipady=10)
    self.command_entry.bind("<Return>", lambda event: self.run_command())
    ttk.Button(bottom, text="💬 Чат", command=self.run_command, style="Accent.TButton").pack(side="left", padx=4)
    ttk.Button(bottom, text="Слухати", command=self.start_voice, style="Accent.TButton").pack(side="left", padx=4)
    ttk.Button(bottom, text="🛑 Стоп", command=self.stop_voice, style="Danger.TButton").pack(side="left", padx=(4, 14))

    self.add_log("Система Джарвіс запущена.")
    self.add_log("Додано: кращий логотип, нижній чат, верхня панель налаштувань, розділи для голосу/миші/самонавчання.")
    self.add_log("У налаштуваннях можна збільшити паузу, довжину фрази, затримку озвучки, рух миші та силу прокрутки.")
    self.refresh_learning_tab()

JarvisApp._build_style = _jarvis42_build_style
JarvisApp._build_ui = _jarvis42_build_ui

_WEB_ALIASES_43 = {
    "youtube": "https://www.youtube.com",
    "ютуб": "https://www.youtube.com",
    "you tube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "гугл": "https://www.google.com",
}

_ECHO_STARTS_43 = [
    "так відкриваю", "так шукаю", "так вводжу", "так записую",
    "відкриваю youtube", "відкриваю google", "шукаю в google",
    "шукаю на youtube", "джарвіс так", "джарвис так",
]

_BAD_INDEX_NAMES_43 = [
    "pyftsubset", "pyftmerge", "pygmentize", "pip", "pip3", "python", "pythonw",
    "wheel", "fonttools", "easy_install", "idle", "uninstall", "setup", "update",
]

# _is_assistant_echo_43() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _is_assistant_echo_43(text: str) -> bool:
    t = _normalize_words_plus_37(text) if '_normalize_words_plus_37' in globals() else str(text).lower()
    t = re.sub(r"[^а-яіїєa-z0-9\s]", " ", t, flags=re.IGNORECASE)
    t = re.sub(r"\s+", " ", t).strip()
    return any(t.startswith(x) for x in _ECHO_STARTS_43)

# _extract_open_target_43() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _extract_open_target_43(text: str) -> str:
    t = _normalize_words_plus_37(text) if '_normalize_words_plus_37' in globals() else str(text).lower()
    t = re.sub(r"^(будь ласка\s+)?(відкрий|запусти|открой|открыть|open|відкрити)\s+", "", t).strip()
    return t

_OLD_PROCESS_VOICE_TEXT_43 = JarvisEngine.process_voice_text

# _process_voice_text_43() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _process_voice_text_43(self, raw_text: str):

    if _is_assistant_echo_43(raw_text):
        try:
            self.log(f"Ігнорую власну озвучку: {raw_text}")
        except Exception:
            pass
        return None
    return _OLD_PROCESS_VOICE_TEXT_43(self, raw_text)

JarvisEngine.process_voice_text = _process_voice_text_43

_OLD_FIND_IN_INDEX_43 = _find_in_index_37 if '_find_in_index_37' in globals() else None

# _find_in_index_43() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _find_in_index_43(query: str):

    q = _normalize_name_37(query) if '_normalize_name_37' in globals() else str(query).lower()
    if q in _WEB_ALIASES_43 or any(x in q.split() for x in ["youtube", "ютуб", "google", "гугл"]):
        return None
    index = read_json(INSTALLED_INDEX_PATH, {}) if 'INSTALLED_INDEX_PATH' in globals() else {}
    if not index:
        return None
    best_key, best_item, best_score = None, None, 0.0
    for key, item in index.items():
        name = str(item.get("name", key)).lower()
        target = str(item.get("target", "")).lower()
        if any(bad in name or bad in target for bad in _BAD_INDEX_NAMES_43):
            continue
        score = max(_score_37(query, key), _score_37(query, item.get("name", ""))) if '_score_37' in globals() else SequenceMatcher(None, q, name).ratio()
        if score > best_score:
            best_key, best_item, best_score = key, item, score

    if best_item and best_score >= 0.72:
        return best_item.get("target", ""), best_item.get("name", best_key), best_item.get("kind", "unknown")
    return None

_find_in_index_37 = _find_in_index_43

_OLD_TRY_OPEN_APP_43 = JarvisEngine.try_open_app

# _try_open_app_43() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_open_app_43(self, text: str):
    t = _normalize_words_plus_37(text) if '_normalize_words_plus_37' in globals() else self.normalize(text)

    if any(t.startswith(prefix) for prefix in ["відкрий ", "запусти ", "открой ", "open ", "відкрити "]):
        target = _extract_open_target_43(t)
        target_first = target.split()[0] if target else ""
        if target in _WEB_ALIASES_43 or target_first in _WEB_ALIASES_43:
            url = _WEB_ALIASES_43.get(target, _WEB_ALIASES_43.get(target_first))
            if "youtube" in url:
                self.set_input_mode("youtube_search")
                return self.open_url(url, "Так, відкриваю YouTube.")
            if "google" in url:
                self.set_input_mode("google_search")
                return self.open_url(url, "Так, відкриваю Google.")

    return _OLD_TRY_OPEN_APP_43(self, text)

JarvisEngine.try_open_app = _try_open_app_43

_OLD_EXECUTE_INNER_43 = JarvisEngine._execute_inner

# _execute_inner_43() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_43(self, raw_text: str, text: str):

    if _is_assistant_echo_43(raw_text) or _is_assistant_echo_43(text):
        return CommandResult(True, "", speak=False)

    t = _normalize_words_plus_37(text) if '_normalize_words_plus_37' in globals() else self.normalize(text)
    if re.match(r"^(відкрий|запусти|открой|open|відкрити)\s+(youtube|ютуб|you tube)\b", t):
        self.set_input_mode("youtube_search")
        return self.open_url("https://www.youtube.com", "Так, відкриваю YouTube.")
    if re.match(r"^(відкрий|запусти|открой|open|відкрити)\s+(google|гугл)\b", t):
        self.set_input_mode("google_search")
        return self.open_url("https://www.google.com", "Так, відкриваю Google.")

    return _OLD_EXECUTE_INNER_43(self, raw_text, text)

JarvisEngine._execute_inner = _execute_inner_43

_OLD_LOAD_CONFIG_44 = JarvisEngine.load_config
# _load_config_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _load_config_44(self) -> Dict:
    cfg = _OLD_LOAD_CONFIG_44(self)
    for k, v in {
        "smart_understanding_enabled": True,
        "ollama_intent_enabled": True,
        "stt_engine": "google",
        "whisper_model_size": "small",
        "whisper_compute_type": "int8",
        "tts_rate": "+0%",
        "edge_tts_voice": "uk-UA-OstapNeural",
        "ignore_while_speaking_seconds": 1.2,
    }.items():
        cfg.setdefault(k, v)
    return cfg
JarvisEngine.load_config = _load_config_44

_FILLER_WORDS_44 = [
    "будь ласка", "пожалуйста", "будь добрий", "будь добра", "можеш", "можешь", "можна", "можно",
    "давай", "ну", "короче", "типу", "типа", "мені", "мне", "будь", "ласка", "пліз", "please",
    "джарвіс", "джервис", "jarvis", "слухай", "скажи", "зроби", "сделай"
]

_SMART_REPLACEMENTS_44 = {

    "ютюбчик": "ютуб", "ютюб": "ютуб", "ютуп": "ютуб", "ютюп": "ютуб", "ю туб": "ютуб",
    "ютубчик": "ютуб", "youtube": "ютуб", "you tube": "ютуб", "ютюбі": "ютуб",

    "гугл": "google", "гуглі": "google", "гугол": "google", "гугле": "google",

    "блакнот": "блокнот", "блокноте": "блокнот", "нотатник": "блокнот", "нататник": "блокнот",
    "notepad": "блокнот", "нотепад": "блокнот",

    "калькулятар": "калькулятор", "калькультор": "калькулятор", "calculator": "калькулятор",

    "мышку": "миша", "мышка": "миша", "мышь": "миша", "курсорчик": "курсор",
    "в право": "вправо", "в лево": "вліво", "налево": "вліво", "направо": "вправо",
    "влево": "вліво", "вправо": "вправо", "вверх": "вгору", "вниз": "вниз",
    "скроль": "скрол", "проскроль": "скрол", "листани": "листай", "пролистай": "скрол",

    "дискорд": "discord", "діскорд": "discord", "дс": "discord", "стим": "steam", "стім": "steam",
    "спотифай": "spotify", "спотіфай": "spotify", "телеграмм": "telegram", "телеграм": "telegram",
}

_ACTION_WORDS_OPEN_44 = ["відкрий", "відкрити", "запусти", "запустити", "открой", "открыть", "включи", "увімкни", "покажи", "open", "start"]
_SEARCH_WORDS_44 = ["знайди", "пошукай", "поищи", "найди", "search", "шукай", "пошук"]
_WRITE_WORDS_44 = ["напиши", "запиши", "надрукуй", "введи", "напечатай", "пиши"]
_SMALL_WORDS_44 = ["трохи", "чуть", "чуть чуть", "немного", "маленько", "ледь"]
_BIG_WORDS_44 = ["сильно", "багато", "много", "далеко", "дуже"]

# _clean_smart_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _clean_smart_44(text: str) -> str:
    t = str(text or "").lower().strip()
    t = t.replace("ё", "е").replace("ґ", "г")
    for a, b in sorted(_SMART_REPLACEMENTS_44.items(), key=lambda x: -len(x[0])):
        t = re.sub(rf"\b{re.escape(a)}\b", b, t, flags=re.IGNORECASE)
    for w in sorted(_FILLER_WORDS_44, key=len, reverse=True):
        t = re.sub(rf"\b{re.escape(w)}\b", " ", t, flags=re.IGNORECASE)
    t = re.sub(r"[^а-яіїєa-z0-9\s\+\-\*/\.,:%]", " ", t, flags=re.IGNORECASE)
    t = re.sub(r"\s+", " ", t).strip()
    return t

_OLD_NORMALIZE_44 = JarvisEngine.normalize
# _normalize_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _normalize_44(self, text: str) -> str:
    base = _OLD_NORMALIZE_44(self, text)
    return _clean_smart_44(base)
JarvisEngine.normalize = _normalize_44

# _contains_any_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _contains_any_44(text: str, words) -> bool:
    return any(re.search(rf"\b{re.escape(w)}\b", text) for w in words)

# _extract_after_words_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _extract_after_words_44(text: str, words) -> str:

    for w in sorted(words, key=len, reverse=True):
        m = re.search(rf"\b{re.escape(w)}\b\s*(.+)$", text)
        if m:
            return m.group(1).strip()
    return ""

# _smart_intent_rules_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _smart_intent_rules_44(text: str) -> Optional[dict]:
    t = _clean_smart_44(text)
    if not t:
        return None

    if _is_assistant_echo_43(t) if '_is_assistant_echo_43' in globals() else False:
        return {"intent": "ignore"}

    if "ютуб" in t or "відео" in t or "видео" in t:
        if _contains_any_44(t, _SEARCH_WORDS_44) or "на ютуб" in t or "в ютуб" in t:
            q = t
            q = re.sub(r"\b(ютуб|відео|видео|на|в|у)\b", " ", q)
            q = _extract_after_words_44(q, _SEARCH_WORDS_44) or q
            q = re.sub(r"\s+", " ", q).strip()
            if q:
                return {"intent": "youtube_search", "query": q}
        if _contains_any_44(t, _ACTION_WORDS_OPEN_44) or "хочу подивитися" in t or "хочу посмотреть" in t or t in ["ютуб", "відео", "видео"]:
            return {"intent": "open_site", "target": "youtube"}

    if "google" in t:
        if _contains_any_44(t, _SEARCH_WORDS_44):
            q = _extract_after_words_44(t, _SEARCH_WORDS_44) or t.replace("google", "")
            q = q.replace("google", "").strip()
            if q:
                return {"intent": "google_search", "query": q}
        if _contains_any_44(t, _ACTION_WORDS_OPEN_44) or t == "google":
            return {"intent": "open_site", "target": "google"}
    if _contains_any_44(t, _SEARCH_WORDS_44):
        q = _extract_after_words_44(t, _SEARCH_WORDS_44) or t
        q = re.sub(r"\b(в інтернеті|в интернете|інтернеті|интернете|google)\b", " ", q)
        q = re.sub(r"\s+", " ", q).strip()
        if q:
            return {"intent": "google_search", "query": q}

    if "блокнот" in t:
        if _contains_any_44(t, _WRITE_WORDS_44):
            content = t
            content = re.sub(r".*?\b(напиши|запиши|надрукуй|введи|напечатай|пиши)\b", "", content).strip()
            content = re.sub(r"\b(в|у|на)?\s*блокнот\b", "", content).strip()
            return {"intent": "notepad_write", "text": content}
        if _contains_any_44(t, _ACTION_WORDS_OPEN_44) or t == "блокнот":
            return {"intent": "open_app", "target": "notepad"}

    math_markers = ["плюс", "мінус", "минус", "помнож", "умнож", "поділ", "подел", "раздел", "+", "-", "*", "/"]
    if "калькулятор" in t:
        if any(x in t for x in math_markers):
            expr_src = t.replace("калькулятор", "")
            return {"intent": "calculator_expression", "text": expr_src}
        if _contains_any_44(t, _ACTION_WORDS_OPEN_44) or t == "калькулятор":
            return {"intent": "open_app", "target": "calculator"}
    if any(x in t for x in ["порахуй", "посчитай", "обчисли", "скільки буде"]):
        return {"intent": "calculator_expression", "text": t}

    if "миша" in t or "курсор" in t:
        multiplier = 0.45 if any(w in t for w in _SMALL_WORDS_44) else (1.8 if any(w in t for w in _BIG_WORDS_44) else 1.0)
        if "вліво" in t:
            return {"intent": "mouse_move", "direction": "left", "multiplier": multiplier}
        if "вправо" in t:
            return {"intent": "mouse_move", "direction": "right", "multiplier": multiplier}
        if "вгору" in t:
            return {"intent": "mouse_move", "direction": "up", "multiplier": multiplier}
        if "вниз" in t:
            return {"intent": "mouse_move", "direction": "down", "multiplier": multiplier}
        if "клік" in t or "клик" in t or "натисни" in t:
            return {"intent": "mouse_click"}

    if "скрол" in t or "прокрути" in t or "листай" in t:
        multiplier = 0.5 if any(w in t for w in _SMALL_WORDS_44) else (2.0 if any(w in t for w in _BIG_WORDS_44) else 1.0)
        if "вгору" in t or "вверх" in t:
            return {"intent": "scroll", "direction": "up", "multiplier": multiplier}
        return {"intent": "scroll", "direction": "down", "multiplier": multiplier}

    if any(x in t for x in ["гучніше", "громче", "додай звук", "збільш звук"]):
        return {"intent": "volume", "direction": "up"}
    if any(x in t for x in ["тихіше", "тише", "зменши звук", "убавь звук"]):
        return {"intent": "volume", "direction": "down"}

    if _contains_any_44(t, _ACTION_WORDS_OPEN_44):
        target = _extract_after_words_44(t, _ACTION_WORDS_OPEN_44)
        if target:

            target = re.sub(r"\b(мені|мне|програму|приложение|додаток)\b", " ", target)
            target = re.sub(r"\s+", " ", target).strip()
            if target:
                return {"intent": "open_app", "target": target}
    return None

# _execute_smart_intent_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_smart_intent_44(self, intent: dict) -> Optional[CommandResult]:
    if not intent or intent.get("intent") in [None, "unknown"]:
        return None
    kind = str(intent.get("intent", ""))
    if kind == "ignore":
        return CommandResult(True, "", speak=False)
    if kind == "open_site":
        target = str(intent.get("target", "")).lower()
        if target in ["youtube", "ютуб"]:
            self.set_input_mode("youtube_search")
            return self.open_url("https://www.youtube.com", "Так, відкриваю YouTube.")
        if target in ["google", "гугл"]:
            self.set_input_mode("google_search")
            return self.open_url("https://www.google.com", "Так, відкриваю Google.")
    if kind == "google_search":
        q = str(intent.get("query", "")).strip()
        if q:
            BrowserLauncher.open_url("https://www.google.com/search?q=" + urllib.parse.quote(q), self.config.get("preferred_browser", "Opera GX"))
            self.set_input_mode("google_search")
            return CommandResult(True, f"Так, шукаю в Google: {q}.")
    if kind == "youtube_search":
        q = str(intent.get("query", "")).strip()
        if q:
            BrowserLauncher.open_url("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q), self.config.get("preferred_browser", "Opera GX"))
            self.set_input_mode("youtube_search")
            return CommandResult(True, f"Так, шукаю на YouTube: {q}.")
    if kind == "notepad_write":
        txt = str(intent.get("text", "")).strip()
        return _jarvis40_open_notepad(self, txt) if '_jarvis40_open_notepad' in globals() else None
    if kind == "calculator_expression":

        res = _jarvis40_open_calculator(self) if '_jarvis40_open_calculator' in globals() else None
        expr_src = str(intent.get("text", "")).strip()
        if res and expr_src:
            time.sleep(0.3)
            expr = _jarvis40_prepare_calculator_expression(expr_src) if '_jarvis40_prepare_calculator_expression' in globals() else expr_src
            if expr:
                paste = _jarvis40_paste_text(expr, press_enter=True) if '_jarvis40_paste_text' in globals() else None
                if paste and paste.ok:
                    self.set_input_mode("calculator_input")
                    return CommandResult(True, f"Так, вводжу в калькулятор: {expr}.")
        return res
    if kind == "open_app":
        target = str(intent.get("target", "")).strip()
        low = target.lower()
        if low in ["notepad", "блокнот"]:
            return _jarvis40_open_notepad(self) if '_jarvis40_open_notepad' in globals() else AppLauncher.open_app("notepad", self.config.get("preferred_browser", "Opera GX"), self.log)
        if low in ["calculator", "калькулятор"]:
            return _jarvis40_open_calculator(self) if '_jarvis40_open_calculator' in globals() else AppLauncher.open_app("calculator", self.config.get("preferred_browser", "Opera GX"), self.log)
        app = AppLauncher.normalize_app_name(target)
        if app:
            return AppLauncher.open_app(app, self.config.get("preferred_browser", "Opera GX"), self.log)

        return self.try_open_app("відкрий " + target)
    if kind == "mouse_move":
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            direction = str(intent.get("direction", ""))
            mult = float(intent.get("multiplier", 1.0) or 1.0)
            x = int(float(self.config.get("mouse_step_x", 260)) * mult)
            y = int(float(self.config.get("mouse_step_y", 220)) * mult)
            dur = float(self.config.get("mouse_duration", 0.12))
            dx = -x if direction == "left" else x if direction == "right" else 0
            dy = -y if direction == "up" else y if direction == "down" else 0
            pyautogui.moveRel(dx, dy, duration=dur)
            return CommandResult(True, f"Так, рухаю курсор {direction}.")
        except Exception as e:
            return CommandResult(False, f"Не вдалося рухати мишу: {e}")
    if kind == "mouse_click":
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            pyautogui.click()
            return CommandResult(True, "Так, клік.")
        except Exception as e:
            return CommandResult(False, f"Не вдалося натиснути мишкою: {e}")
    if kind == "scroll":
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            direction = str(intent.get("direction", "down"))
            mult = float(intent.get("multiplier", 1.0) or 1.0)
            base = int(self.config.get("scroll_up_amount" if direction == "up" else "scroll_down_amount", 8))
            amount = max(1, int(base * mult))
            pyautogui.scroll(amount if direction == "up" else -amount)
            return CommandResult(True, f"Так, прокручую {'вгору' if direction == 'up' else 'вниз'} на {amount}.")
        except Exception as e:
            return CommandResult(False, f"Не вдалося прокрутити: {e}")
    if kind == "volume":
        return self.volume(str(intent.get("direction", "up")))
    return None

_OLD_CLASSIFY_44 = OllamaAssistant.classify
# _classify_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _classify_44(self, text: str) -> dict:

    try:
        model = self.choose_model(False)
        prompt = (
            "Ти модуль розуміння команд для голосового помічника Джарвіс. "
            "Користувач може говорити українською, російською або змішано, з помилками. "
            "Поверни ТІЛЬКИ JSON без markdown. "
            "Доступні intent: open_site, open_app, google_search, youtube_search, notepad_write, "
            "calculator_expression, mouse_move, mouse_click, scroll, volume, unknown. "
            "Поля: intent, target, query, text, direction, multiplier. "
            "target для сайтів: youtube або google. direction: left/right/up/down. "
            "Приклади: 'хочу подивитися відео' => {\"intent\":\"open_site\",\"target\":\"youtube\"}; "
            "'запиши в блокнот привіт' => {\"intent\":\"notepad_write\",\"text\":\"привіт\"}. "
            "Команда: " + text
        )
        payload = {"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.0, "num_predict": 140}}
        raw = str(self._request_json("/api/generate", payload=payload).get("response", ""))
        m = re.search(r"\{.*\}", raw, flags=re.S)
        if m:
            return json.loads(m.group(0))
    except Exception as e:
        self.log(f"Smart AI-класифікація не спрацювала: {e}")
    return _OLD_CLASSIFY_44(self, text)
OllamaAssistant.classify = _classify_44

_OLD_EXECUTE_AI_CLASSIFICATION_44 = JarvisEngine.execute_ai_classification
# _execute_ai_classification_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_ai_classification_44(self, text: str) -> Optional[CommandResult]:
    if not bool(self.config.get("ollama_intent_enabled", True)):
        return None
    data = self.ai.classify(text)
    res = _execute_smart_intent_44(self, data)
    if res:
        return res
    return _OLD_EXECUTE_AI_CLASSIFICATION_44(self, text)
JarvisEngine.execute_ai_classification = _execute_ai_classification_44

_OLD_EXECUTE_INNER_44 = JarvisEngine._execute_inner
# _execute_inner_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_44(self, raw_text: str, text: str) -> CommandResult:

    if self.input_mode in ["dictation", "calculator_input"] and time.time() <= self.input_expires:
        ctx = self.continue_context_input(text)
        if ctx:
            return ctx
    if bool(self.config.get("smart_understanding_enabled", True)):
        intent = _smart_intent_rules_44(raw_text) or _smart_intent_rules_44(text)
        if intent:
            res = _execute_smart_intent_44(self, intent)
            if res:
                try:
                    self.log(f"Smart intent: {intent}")
                except Exception:
                    pass
                return res
    return _OLD_EXECUTE_INNER_44(self, raw_text, text)
JarvisEngine._execute_inner = _execute_inner_44

_OLD_SPEECH_RUN_44 = GoogleSpeechWorker._run
# _speech_run_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _speech_run_44(self) -> None:
    engine_name = str(self.engine.config.get("stt_engine", "google")).lower().strip()
    if engine_name != "whisper":
        return _OLD_SPEECH_RUN_44(self)
    try:
        # import speech_recognition as sr — підключає модуль speech_recognition для роботи програми.
        import speech_recognition as sr
        # from faster_whisper import WhisperModel — підключає потрібні класи або функції з бібліотеки.
        from faster_whisper import WhisperModel
        # import tempfile — підключає модуль tempfile для роботи програми.
        import tempfile
    except Exception as e:
        self.output_queue.put(("error", "Whisper-режим недоступний. Встановіть: pip install faster-whisper sounddevice numpy. Деталі: " + str(e)))
        self.output_queue.put(("log", "Повертаюся до Google Speech Recognition."))
        return _OLD_SPEECH_RUN_44(self)

    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True
    try:
        recognizer.pause_threshold = float(self.engine.config.get("pause_threshold", 1.55))
        recognizer.non_speaking_duration = float(self.engine.config.get("non_speaking_duration", 0.65))
    except Exception:
        pass
    timeout = int(self.engine.config.get("voice_timeout_seconds", 7))
    phrase_limit = int(self.engine.config.get("phrase_time_limit_seconds", 14))
    model_size = str(self.engine.config.get("whisper_model_size", "small"))
    compute_type = str(self.engine.config.get("whisper_compute_type", "int8"))
    try:
        self.output_queue.put(("log", f"Завантажую faster-whisper модель: {model_size} ({compute_type}). Перший запуск може бути довшим."))
        model = WhisperModel(model_size, device="cpu", compute_type=compute_type)
        with sr.Microphone() as source:
            self.output_queue.put(("log", "Калібрування мікрофона для Whisper…"))
            recognizer.adjust_for_ambient_noise(source, duration=1.0)
            self.output_queue.put(("log", "Whisper-режим запущено. Говоріть природно, можна з паузами."))
            while self.running:
                try:
                    audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
                    wav = audio.get_wav_data()
                    tmp = Path(tempfile.gettempdir()) / "jarvis_whisper_input.wav"
                    tmp.write_bytes(wav)
                    segments, info = model.transcribe(str(tmp), language="uk", beam_size=5, vad_filter=True)
                    text = " ".join(seg.text.strip() for seg in segments).strip()
                    if text:
                        self.output_queue.put(("command", text))
                    else:
                        self.output_queue.put(("log", "Whisper не почув текст. Повторіть."))
                except sr.WaitTimeoutError:
                    continue
                except Exception as e:
                    self.output_queue.put(("error", f"Помилка Whisper-розпізнавання: {e}"))
    except Exception as e:
        self.output_queue.put(("error", f"Не вдалося запустити Whisper-режим: {e}"))
    finally:
        self.running = False
        self.output_queue.put(("log", "Голосовий режим зупинено."))
GoogleSpeechWorker._run = _speech_run_44

_OLD_BUILD_UI_44 = JarvisApp._build_ui
# _build_ui_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_44(self):
    _OLD_BUILD_UI_44(self)
    try:

        box = tk.Frame(self.tab_settings, bg=self.COLORS.get("card", "#0b1220"), highlightbackground="#164e63", highlightthickness=1)
        box.pack(fill="x", padx=18, pady=(0, 16))
        tk.Label(box, text="🧠 Smart Understanding / Voice Pro", bg=self.COLORS.get("card", "#0b1220"), fg="#22d3ee", font=("Segoe UI", 13, "bold")).grid(row=0, column=0, columnspan=4, sticky="w", padx=12, pady=(10, 6))
        self.smart_var = tk.BooleanVar(value=bool(self.engine.config.get("smart_understanding_enabled", True)))
        self.ollama_intent_var = tk.BooleanVar(value=bool(self.engine.config.get("ollama_intent_enabled", True)))
        ttk.Checkbutton(box, text="Розуміти природні команди з помилками", variable=self.smart_var, command=self.sync_settings_from_ui).grid(row=1, column=0, columnspan=2, sticky="w", padx=12, pady=4)
        ttk.Checkbutton(box, text="Використовувати Ollama для незрозумілих команд", variable=self.ollama_intent_var, command=self.sync_settings_from_ui).grid(row=1, column=2, columnspan=2, sticky="w", padx=12, pady=4)
        tk.Label(box, text="Розпізнавання", bg=self.COLORS.get("card", "#0b1220"), fg="#d7efff").grid(row=2, column=0, sticky="w", padx=12, pady=6)
        self.stt_engine_var = tk.StringVar(value=str(self.engine.config.get("stt_engine", "google")))
        ttk.Combobox(box, textvariable=self.stt_engine_var, values=["google", "whisper"], state="readonly", width=12).grid(row=2, column=1, sticky="w", padx=8, pady=6)
        tk.Label(box, text="Голос", bg=self.COLORS.get("card", "#0b1220"), fg="#d7efff").grid(row=2, column=2, sticky="w", padx=12, pady=6)
        self.voice_name_var = tk.StringVar(value=str(self.engine.config.get("edge_tts_voice", "uk-UA-OstapNeural")))
        ttk.Combobox(box, textvariable=self.voice_name_var, values=["uk-UA-OstapNeural", "ru-RU-DmitryNeural", "en-US-GuyNeural"], state="readonly", width=24).grid(row=2, column=3, sticky="w", padx=8, pady=6)
        ttk.Button(box, text="Зберегти Smart/Voice", command=self.sync_settings_from_ui, style="Accent.TButton").grid(row=3, column=0, sticky="w", padx=12, pady=(6, 12))
    except Exception as e:
        try:
            self.add_log(f"Не вдалося додати Smart/Voice панель: {e}")
        except Exception:
            pass
JarvisApp._build_ui = _build_ui_44

_OLD_SYNC_SETTINGS_44 = JarvisApp.sync_settings_from_ui
# _sync_settings_from_ui_44() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _sync_settings_from_ui_44(self):
    try:
        _OLD_SYNC_SETTINGS_44(self)
    except Exception:
        pass
    try:
        if hasattr(self, "smart_var"):
            self.engine.config["smart_understanding_enabled"] = bool(self.smart_var.get())
        if hasattr(self, "ollama_intent_var"):
            self.engine.config["ollama_intent_enabled"] = bool(self.ollama_intent_var.get())
        if hasattr(self, "stt_engine_var"):
            self.engine.config["stt_engine"] = str(self.stt_engine_var.get())
        if hasattr(self, "voice_name_var"):
            self.engine.config["edge_tts_voice"] = str(self.voice_name_var.get())
        self.engine.save_config()
        self.add_log("Smart/Voice налаштування збережено.")
    except Exception as e:
        try:
            self.add_log(f"Помилка збереження Smart/Voice налаштувань: {e}")
        except Exception:
            pass
JarvisApp.sync_settings_from_ui = _sync_settings_from_ui_44

JARVIS_45_VERSION = "Selected Commands"

JARVIS_45_VOICES = {
    "Українська — чоловічий Ostap": "uk-UA-OstapNeural",
}

JARVIS_45_COMMANDS = [
    "увімкни бачення екрана", "вимкни бачення екрана", "що на екрані", "проаналізуй екран",
    "зміни голос на чоловічий", "зміни голос на чоловічий", "говори повільніше", "говори швидше", "вимкни озвучку", "увімкни озвучку",
    "увімкни disabled_feature", "вимкни disabled_feature", "увімкни disabled_feature", "вимкни disabled_feature",
    "зроби скріншот", "знайди на YouTube ...", "знайди в Google ...", "напиши в блокноті: ...",
    "увімкни disabled_panel", "вимкни disabled_panel", "експортуй історію команд", "покажи аналітику",
]

_OLD_LOAD_CONFIG_45 = JarvisEngine.load_config
# _load_config_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _load_config_45(self) -> Dict:
    cfg = _OLD_LOAD_CONFIG_45(self)
    defaults = {
        "screen_vision_enabled": False,
        "safe_mode_enabled": True,
        "confirm_risky_actions": True,
        "clarify_unknown_enabled": True,
        "mini_mode_enabled": False,
        "tts_rate": "+0%",
        "stt_language_ui": "uk-UA",
        "analytics_enabled": True,
        "last_action_text": "",
    }
    for k, v in defaults.items():
        cfg.setdefault(k, v)
    return cfg
JarvisEngine.load_config = _load_config_45

# _j45_norm() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_norm(text: str) -> str:
    try:
        t = _normalize_words_plus_37(text)
    except Exception:
        t = str(text).lower()
    t = t.replace("ё", "е")
    repl = {
        "ютюб": "ютуб", "ютуп": "ютуб", "ю туб": "ютуб", "youtube": "ютуб",
        "гугле": "гугл", "google": "гугл",
        "скриншот": "скріншот", "скрін": "скріншот", "screenshot": "скріншот",
        "блакнот": "блокнот", "нотатник": "блокнот", "notepad": "блокнот",
        "женский": "чоловічий", "мужской": "чоловічий", "мужский": "чоловічий",
        "голосніше": "гучніше", "тиший": "тихіше", "выключи": "вимкни", "включи": "увімкни",
    }
    for a,b in repl.items():
        t = t.replace(a,b)
    t = re.sub(r"[^а-яіїєґa-z0-9%+\-:\s]", " ", t, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", t).strip()

# _j45_extract_after() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_extract_after(text: str, patterns) -> str:
    t = _j45_norm(text)
    for p in patterns:
        m = re.search(p, t, flags=re.I)
        if m:
            return (m.group(1) if m.groups() else "").strip(" :.-")
    return ""

# _j45_open_notepad_and_type() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_open_notepad_and_type(engine, value: str = "") -> CommandResult:
    try:
        subprocess.Popen(["notepad.exe"])
        time.sleep(0.8)
        if value:
            pyperclip.copy(value)
            try:
                # import pyautogui — підключає модуль pyautogui для роботи програми.
                import pyautogui
                pyautogui.hotkey("ctrl", "v")
            except Exception:
                pass
        try:
            engine.set_input_mode("dictation")
        except Exception:
            pass
        return CommandResult(True, "Відкриваю блокнот" + (f" і записую: {value}" if value else ". Можете диктувати текст."))
    except Exception as e:
        return CommandResult(False, f"Не вдалося відкрити блокнот: {e}")

# _j45_make_screenshot() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_make_screenshot(engine) -> CommandResult:
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
        target_dir = Path.home() / "Desktop" / "Jarvis"
        target_dir.mkdir(parents=True, exist_ok=True)
        filename = "screenshot_" + _dt.datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
        path = target_dir / filename
        img = pyautogui.screenshot()
        img.save(path)
        return CommandResult(True, f"Скріншот збережено: {path}")
    except Exception as e:
        return CommandResult(False, f"Не вдалося зробити скріншот: {e}")

# _j45_export_history() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_export_history(engine) -> CommandResult:
    try:
        target_dir = Path.home() / "Desktop" / "Jarvis"
        target_dir.mkdir(parents=True, exist_ok=True)
        out = target_dir / ("jarvis_history_export_" + _dt.datetime.now().strftime("%Y%m%d_%H%M%S") + ".txt")
        lines = []
        if HISTORY_PATH.exists():
            for line in HISTORY_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
                if not line.strip():
                    continue
                try:
                    obj = json.loads(line)
                    lines.append(f"[{obj.get('time','')}] {obj.get('type','')}: {obj.get('text','')}")
                except Exception:
                    lines.append(line)
        else:
            lines.append("Історія команд ще порожня.")
        out.write_text("\n".join(lines), encoding="utf-8")
        return CommandResult(True, f"Історію команд експортовано: {out}")
    except Exception as e:
        return CommandResult(False, f"Не вдалося експортувати історію: {e}")

# _j45_analytics_text() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_analytics_text(engine) -> str:
    total = success = errors = 0
    phrases = {}
    try:
        if HISTORY_PATH.exists():
            for line in HISTORY_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
                if not line.strip():
                    continue
                total += 1
                try:
                    obj = json.loads(line)
                    txt = str(obj.get("text", "")).strip().lower()
                    typ = str(obj.get("type", ""))
                    if "error" in typ or "невідом" in txt:
                        errors += 1
                    else:
                        success += 1
                    if txt:
                        phrases[txt] = phrases.get(txt, 0) + 1
                except Exception:
                    pass
    except Exception:
        pass
    top = sorted(phrases.items(), key=lambda x: x[1], reverse=True)[:5]
    top_text = ", ".join(f"{k} ({v})" for k,v in top) if top else "немає даних"
    return (
        f"Аналітика Джарвіса:\n"
        f"• Усього записів в історії: {total}\n"
        f"• Орієнтовно успішних: {success}\n"
        f"• Орієнтовно помилок/невідомих: {errors}\n"
        f"• Найчастіші фрази: {top_text}\n"
        f"• Бачення екрана: {'увімкнено' if engine.config.get('screen_vision_enabled') else 'вимкнено'}\n"
        f"• Службова функція: {'увімкнено' if engine.config.get('safe_mode_enabled') else 'вимкнено'}\n"
        f"• Службова функція: {'увімкнено' if engine.config.get('confirm_risky_actions') else 'вимкнено'}"
    )

# _j45_is_explicit_search_google() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_is_explicit_search_google(t: str) -> bool:
    return any(x in t for x in ["знайди в гугл", "знайди у гугл", "пошук в гугл", "пошук у гугл", "google search", "шукай в гугл"])

# _j45_is_explicit_search_youtube() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_is_explicit_search_youtube(t: str) -> bool:
    return any(x in t for x in ["знайди на ютуб", "пошук на ютуб", "шукай на ютуб", "youtube search"])

_OLD_EXECUTE_INNER_45 = JarvisEngine._execute_inner
# _execute_inner_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_45(self, raw_text: str, text: str) -> CommandResult:
    t = _j45_norm(raw_text or text)

    pending = getattr(self, "_j45_pending_confirmation", None)
    if pending:
        if any(x in t for x in ["так", "підтверджую", "да", "yes", "виконай"]):
            self._j45_pending_confirmation = None
            action = pending.get("action")
            if action == "exit":
                return CommandResult(True, "Підтверджено. Завершення роботи можна виконати через кнопку закриття програми.")
            if action == "shutdown":
                try:
                    subprocess.Popen(["shutdown", "/s", "/t", "10"])
                    return CommandResult(True, "Підтверджено. Комп'ютер буде вимкнено через 10 секунд.")
                except Exception as e:
                    return CommandResult(False, f"Не вдалося вимкнути комп'ютер: {e}")
            return CommandResult(True, "Підтверджено.")
        if any(x in t for x in ["ні", "нет", "скасуй", "відміна", "cancel"]):
            self._j45_pending_confirmation = None
            return CommandResult(True, "Дію скасовано.")
        return CommandResult(True, "Підтвердіть дію словами 'так' або скасуйте словами 'ні / скасуй'.")

    if any(x in t for x in ["увімкни бачення екрана", "включи бачення екрана", "увімкни аналіз екрана"]):
        self.config["screen_vision_enabled"] = True; self.save_config()
        return CommandResult(True, "Бачення екрана увімкнено. Тепер можна сказати: що на екрані або проаналізуй екран.")
    if any(x in t for x in ["вимкни бачення екрана", "выключи бачення екрана", "вимкни аналіз екрана"]):
        self.config["screen_vision_enabled"] = False; self.save_config()
        return CommandResult(True, "Бачення екрана вимкнено. Екран не аналізується.")
    if any(x in t for x in ["що на екрані", "проаналізуй екран", "аналізуй екран", "подивись на екран"]):
        if not bool(self.config.get("screen_vision_enabled", False)):
            return CommandResult(True, "Бачення екрана зараз вимкнено. Увімкніть його кнопкою або скажіть: увімкни бачення екрана.")
        return self.screen_analyze()

    if any(x in t for x in ["вимкни озвучку", "не говори", "тихий режим"]):
        self.config["speak_enabled"] = False; self.save_config()
        return CommandResult(True, "Озвучку вимкнено. Тепер відповідь буде тільки в чаті.", speak=False)
    if any(x in t for x in ["увімкни озвучку", "говори вголос", "включи озвучку"]):
        self.config["speak_enabled"] = True; self.save_config()
        return CommandResult(True, "Озвучку увімкнено.", speak=True)
    if any(x in t for x in ["говори повільніше", "говори медленнее", "повільніше"]):
        self.config["tts_rate"] = "-20%"; self.save_config()
        return CommandResult(True, "Добре, говоритиму повільніше.")
    if any(x in t for x in ["говори швидше", "быстрее", "швидше"]):
        self.config["tts_rate"] = "+20%"; self.save_config()
        return CommandResult(True, "Добре, говоритиму швидше.")
    if any(x in t for x in ["зміни голос на чоловічий", "голос Ostap", "змінити голос"]):
        self.config["edge_tts_voice"] = "uk-UA-OstapNeural"; self.save_config()
        return CommandResult(True, "У цій версії використовується український голос Ostap.")
    if any(x in t for x in ["зміни голос на чоловічий", "чоловічий голос", "мужской голос"]):
        self.config["edge_tts_voice"] = "uk-UA-OstapNeural"; self.save_config()
        return CommandResult(True, "Голос змінено на чоловічий український.")

    if "увімкни disabled_feature" in t:
        self.config["safe_mode_enabled"] = True; self.save_config(); return CommandResult(True, "Службова функція увімкнено.")
    if "вимкни disabled_feature" in t:
        self.config["safe_mode_enabled"] = False; self.save_config(); return CommandResult(True, "Службова функція вимкнено.")
    if any(x in t for x in ["увімкни підтвердження", "включи підтвердження"]):
        self.config["confirm_risky_actions"] = True; self.save_config(); return CommandResult(True, "Службова функція увімкнено.")
    if any(x in t for x in ["вимкни підтвердження", "выключи підтвердження"]):
        self.config["confirm_risky_actions"] = False; self.save_config(); return CommandResult(True, "Службова функція вимкнено.")

    risky = any(x in t for x in ["вимкни комп", "выключи комп", "shutdown", "перезавантаж", "видали", "удали", "закрий всі", "закрой все", "завершити роботу"])
    if risky and bool(self.config.get("confirm_risky_actions", True)):
        action = "shutdown" if any(x in t for x in ["вимкни комп", "выключи комп", "shutdown"]) else "risky"
        self._j45_pending_confirmation = {"action": action, "text": raw_text}
        return CommandResult(True, "Це ризикова дія. Підтвердіть словами 'так' або скажіть 'скасуй'.")

    if any(x in t for x in ["зроби скріншот", "сделай скріншот", "збережи скріншот", "скріншот"]):
        return _j45_make_screenshot(self)

    if _j45_is_explicit_search_youtube(t):
        query = _j45_extract_after(t, [r"(?:знайди|пошук|шукай)\s+на\s+ютуб(?:і|е)?\s+(.+)", r"youtube search\s+(.+)"])
        if not query:
            return CommandResult(True, "Що саме знайти на YouTube?")
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
        BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
        return CommandResult(True, f"Шукаю на YouTube: {query}")
    if _j45_is_explicit_search_google(t):
        query = _j45_extract_after(t, [r"(?:знайди|пошук|шукай)\s+(?:в|у)\s+гугл(?:і|е)?\s+(.+)", r"google search\s+(.+)"])
        if not query:
            return CommandResult(True, "Що саме знайти в Google?")
        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
        BrowserLauncher.open_url(url, self.config.get("preferred_browser", "Opera GX"))
        return CommandResult(True, f"Шукаю в Google: {query}")

    if any(x in t for x in ["напиши в блокнот", "напиши в блокноті", "запиши в блокнот", "запиши в блокноті"]):
        value = _j45_extract_after(raw_text, [r"(?:напиши|запиши)\s+(?:в|у)\s+блокнот(?:і)?\s*[:\-]?\s*(.+)", r"(?:напиши|запиши)\s+(?:в|у)\s+notepad\s*[:\-]?\s*(.+)"])
        if not value:
            return _j45_open_notepad_and_type(self, "")
        return _j45_open_notepad_and_type(self, value)

    if any(x in t for x in ["увімкни disabled_panel", "включи disabled_panel", "disabled_panel", "disabled_panel поверх"]):
        self.config["mini_mode_enabled"] = True
        self.config["__open_mini_window"] = True
        self.save_config()
        return CommandResult(True, "Службовий режим увімкнено.")
    if any(x in t for x in ["вимкни disabled_panel", "закрий disabled_panel", "выключи disabled_panel"]):
        self.config["mini_mode_enabled"] = False
        self.config["__close_mini_window"] = True
        self.save_config()
        return CommandResult(True, "Службовий режим вимкнено.")

    if any(x in t for x in ["експортуй історію", "експорт історії", "експортуй журнал", "export history"]):
        return _j45_export_history(self)
    if any(x in t for x in ["покажи аналітику", "аналітика", "статистика команд"]):
        return CommandResult(True, _j45_analytics_text(self), speak=False)

    if any(x in t for x in ["що ти вмієш", "покажи команди", "список команд", "допомога"]):
        return CommandResult(True, "Обрані команди Джарвіса:\n• " + "\n• ".join(JARVIS_45_COMMANDS), speak=False)

    result = _OLD_EXECUTE_INNER_45(self, raw_text, text)

    try:
        if bool(self.config.get("clarify_unknown_enabled", True)):
            msg = str(getattr(result, "message", ""))
            explicit_google = _j45_is_explicit_search_google(t) or "знайди" in t or "пошук" in t or "шукай" in t
            if msg.lower().startswith("так, шукаю в google") and not explicit_google:
                return CommandResult(True, "Я не зовсім зрозумів команду. Ви хотіли відкрити програму, знайти в Google, знайти на YouTube чи написати в блокноті?", speak=True)
    except Exception:
        pass
    return result
JarvisEngine._execute_inner = _execute_inner_45

_OLD_SPEAK_EDGE_45 = JarvisEngine.speak

# _speak_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _speak_45(self, text: str, force: bool = False) -> None:

    return _OLD_SPEAK_EDGE_45(self, text, force=force)
JarvisEngine.speak = _speak_45

# _j45_simple_label() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j45_simple_label(parent, text, size=11, color=None, bold=False):
    bg = getattr(parent, "cget", lambda x: "#0b1224")("bg") if hasattr(parent, "cget") else "#0b1224"
    return tk.Label(parent, text=text, bg=bg, fg=color or "#d7efff", font=("Segoe UI", size, "bold" if bold else "normal"), justify="left")

_OLD_BUILD_UI_45 = JarvisApp._build_ui
# _build_ui_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_45(self):
    _OLD_BUILD_UI_45(self)
    try:

        quick = tk.Frame(self, bg=self.COLORS.get("panel", "#07111f"), highlightbackground="#164e63", highlightthickness=1)
        quick.pack(fill="x", padx=14, pady=(0, 8))
        ttk.Button(quick, text="👁 Бачення екрана", command=self.toggle_screen_vision_45, style="Accent.TButton").pack(side="left", padx=8, pady=8)
        ttk.Button(quick, text="📸 Скріншот", command=self.make_screenshot_45).pack(side="left", padx=8, pady=8)
        ttk.Button(quick, text="Аналітика", command=lambda: self.notebook.select(self.tab_analytics_45) if hasattr(self, 'tab_analytics_45') else None).pack(side="left", padx=8, pady=8)
        ttk.Button(quick, text="🪟 Службовий режим", command=self.open_mini_mode_45).pack(side="left", padx=8, pady=8)
        ttk.Button(quick, text="📤 Експорт історії", command=self.export_history_45).pack(side="left", padx=8, pady=8)

        self.tab_voice_45 = tk.Frame(self.notebook, bg=self.COLORS.get("card", "#0b1224"))
        self.notebook.add(self.tab_voice_45, text="🔊 Голос")
        vbox = tk.Frame(self.tab_voice_45, bg=self.COLORS.get("card", "#0b1224"))
        vbox.pack(fill="x", padx=18, pady=18)
        _j45_simple_label(vbox, "Розділ “Голос”", 16, "#22d3ee", True).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))
        self.voice_choice_45 = tk.StringVar(value=str(self.engine.config.get("edge_tts_voice", "uk-UA-OstapNeural")))
        tk.Label(vbox, text="Голос / мова", bg=self.COLORS.get("card", "#0b1224"), fg="#d7efff", font=("Segoe UI", 11, "bold")).grid(row=1, column=0, sticky="w", pady=6)
        ttk.Combobox(vbox, textvariable=self.voice_choice_45, values=list(JARVIS_45_VOICES.values()), state="readonly", width=30).grid(row=1, column=1, sticky="w", pady=6)
        self.tts_rate_choice_45 = tk.StringVar(value=str(self.engine.config.get("tts_rate", "+0%")))
        tk.Label(vbox, text="Швидкість", bg=self.COLORS.get("card", "#0b1224"), fg="#d7efff", font=("Segoe UI", 11, "bold")).grid(row=2, column=0, sticky="w", pady=6)
        ttk.Combobox(vbox, textvariable=self.tts_rate_choice_45, values=["-30%", "-20%", "-10%", "+0%", "+10%", "+20%", "+30%"], state="readonly", width=12).grid(row=2, column=1, sticky="w", pady=6)
        self.speak_enabled_45 = tk.BooleanVar(value=bool(self.engine.config.get("speak_enabled", True)))
        ttk.Checkbutton(vbox, text="Озвучувати відповіді", variable=self.speak_enabled_45, command=self.sync_settings_from_ui).grid(row=3, column=0, columnspan=2, sticky="w", pady=6)
        ttk.Button(vbox, text="Зберегти голос", command=self.sync_settings_from_ui, style="Accent.TButton").grid(row=4, column=0, sticky="w", pady=(12, 4))
        _j45_simple_label(self.tab_voice_45, "Голосові команди: чоловічий, говори повільніше, говори швидше, вимкни озвучку, увімкни озвучку.", 10, "#8aa7bd").pack(anchor="w", padx=18, pady=10)

        self.tab_understanding_45 = tk.Frame(self.notebook, bg=self.COLORS.get("card", "#0b1224"))
        self.notebook.add(self.tab_understanding_45, text="🧠 Розуміння")
        ubox = tk.Frame(self.tab_understanding_45, bg=self.COLORS.get("card", "#0b1224"))
        ubox.pack(fill="x", padx=18, pady=18)
        _j45_simple_label(ubox, "Розділ “Розуміння команд”", 16, "#22d3ee", True).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))
        self.clarify_unknown_var_45 = tk.BooleanVar(value=bool(self.engine.config.get("clarify_unknown_enabled", True)))
        self.safe_mode_var_45 = tk.BooleanVar(value=bool(self.engine.config.get("safe_mode_enabled", True)))
        self.confirm_actions_var_45 = tk.BooleanVar(value=bool(self.engine.config.get("confirm_risky_actions", True)))
        ttk.Checkbutton(ubox, text="Не зрозумів — уточни", variable=self.clarify_unknown_var_45, command=self.sync_settings_from_ui).grid(row=1, column=0, sticky="w", pady=5)
        ttk.Checkbutton(ubox, text="Службова функція", variable=self.safe_mode_var_45, command=self.sync_settings_from_ui).grid(row=2, column=0, sticky="w", pady=5)
        ttk.Checkbutton(ubox, text="Службова функція", variable=self.confirm_actions_var_45, command=self.sync_settings_from_ui).grid(row=3, column=0, sticky="w", pady=5)
        ttk.Button(ubox, text="Зберегти розуміння", command=self.sync_settings_from_ui, style="Accent.TButton").grid(row=4, column=0, sticky="w", pady=(12, 4))
        _j45_simple_label(self.tab_understanding_45, "Приклади: знайди на YouTube ..., знайди в Google ..., напиши в блокноті: ..., зроби скріншот.", 10, "#8aa7bd").pack(anchor="w", padx=18, pady=10)

        self.tab_screen_45 = tk.Frame(self.notebook, bg=self.COLORS.get("card", "#0b1224"))
        self.notebook.add(self.tab_screen_45, text="👁 Екран")
        self.screen_status_label_45 = _j45_simple_label(self.tab_screen_45, "", 14, "#22d3ee", True)
        self.screen_status_label_45.pack(anchor="w", padx=18, pady=(18, 8))
        ttk.Button(self.tab_screen_45, text="👁 Увімкнути/вимкнути бачення екрана", command=self.toggle_screen_vision_45, style="Accent.TButton").pack(anchor="w", padx=18, pady=8)
        ttk.Button(self.tab_screen_45, text="Проаналізувати екран зараз", command=lambda: self.run_text_command_45("проаналізуй екран")).pack(anchor="w", padx=18, pady=8)
        _j45_simple_label(self.tab_screen_45, "Голосові команди: увімкни бачення екрана, вимкни бачення екрана, що на екрані, проаналізуй екран.", 10, "#8aa7bd").pack(anchor="w", padx=18, pady=10)
        self.update_screen_status_45()

        self.tab_analytics_45 = tk.Frame(self.notebook, bg=self.COLORS.get("card", "#0b1224"))
        self.notebook.add(self.tab_analytics_45, text="Аналітика")
        self.analytics_box_45 = tk.Text(self.tab_analytics_45, bg="#020617", fg="#d7efff", insertbackground="white", relief="flat", font=("Consolas", 10), wrap="word")
        self.analytics_box_45.pack(fill="both", expand=True, padx=14, pady=14)
        ttk.Button(self.tab_analytics_45, text="Оновити аналітику", command=self.refresh_analytics_45, style="Accent.TButton").pack(anchor="w", padx=14, pady=(0, 14))
        self.refresh_analytics_45()

        self.add_log("Jarvis додано обрані команди, голос, розуміння, аналітику, екран, скріншот, пошук YouTube/Google, блокнот, звичайний режим.")
    except Exception as e:
        try:
            self.add_log(f"Не вдалося додати UI: {e}")
        except Exception:
            pass
JarvisApp._build_ui = _build_ui_45

# _run_text_command_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _run_text_command_45(self, text: str):
    try:
        self.command_var.set(text)
        return self.run_command()
    except Exception:
        result = self.engine.execute(text)
        self.handle_result(result)
JarvisApp.run_text_command_45 = _run_text_command_45

# _toggle_screen_vision_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _toggle_screen_vision_45(self):
    val = not bool(self.engine.config.get("screen_vision_enabled", False))
    self.engine.config["screen_vision_enabled"] = val
    self.engine.save_config()
    self.update_screen_status_45()
    self.add_log("Бачення екрана: " + ("увімкнено" if val else "вимкнено"))
JarvisApp.toggle_screen_vision_45 = _toggle_screen_vision_45

# _update_screen_status_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _update_screen_status_45(self):
    try:
        val = bool(self.engine.config.get("screen_vision_enabled", False))
        self.screen_status_label_45.config(text="Бачення екрана: " + ("УВІМКНЕНО" if val else "ВИМКНЕНО"))
    except Exception:
        pass
JarvisApp.update_screen_status_45 = _update_screen_status_45

# _make_screenshot_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _make_screenshot_45(self):
    self.handle_result(_j45_make_screenshot(self.engine))
JarvisApp.make_screenshot_45 = _make_screenshot_45

# _export_history_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _export_history_45(self):
    self.handle_result(_j45_export_history(self.engine))
JarvisApp.export_history_45 = _export_history_45

# _refresh_analytics_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _refresh_analytics_45(self):
    try:
        self.analytics_box_45.delete("1.0", "end")
        self.analytics_box_45.insert("end", _j45_analytics_text(self.engine))
    except Exception:
        pass
JarvisApp.refresh_analytics_45 = _refresh_analytics_45

# _open_mini_mode_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _open_mini_mode_45(self):
    try:
        if hasattr(self, "mini_window_45") and self.mini_window_45.winfo_exists():
            self.mini_window_45.lift()
            return
    except Exception:
        pass
    win = tk.Toplevel(self)
    self.mini_window_45 = win
    win.title("Джарвіс")
    win.geometry("330x135+80+80")
    win.configure(bg="#020617")
    win.attributes("-topmost", True)
    tk.Label(win, text="🎙 Джарвіс", bg="#020617", fg="#22d3ee", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=14, pady=(12, 4))
    tk.Label(win, text="Службове вікно", bg="#020617", fg="#d7efff", font=("Segoe UI", 10)).pack(anchor="w", padx=14)
    row = tk.Frame(win, bg="#020617")
    row.pack(fill="x", padx=12, pady=12)
    ttk.Button(row, text="Слухати", command=self.start_voice, style="Accent.TButton").pack(side="left", padx=4)
    ttk.Button(row, text="■ Стоп", command=self.stop_voice).pack(side="left", padx=4)
    ttk.Button(row, text="×", command=win.destroy).pack(side="right", padx=4)
JarvisApp.open_mini_mode_45 = _open_mini_mode_45

_OLD_SYNC_SETTINGS_45 = JarvisApp.sync_settings_from_ui
# _sync_settings_from_ui_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _sync_settings_from_ui_45(self):
    try:
        _OLD_SYNC_SETTINGS_45(self)
    except Exception:
        pass
    try:
        if hasattr(self, "voice_choice_45"):
            self.engine.config["edge_tts_voice"] = self.voice_choice_45.get()
        if hasattr(self, "tts_rate_choice_45"):
            self.engine.config["tts_rate"] = self.tts_rate_choice_45.get()
        if hasattr(self, "speak_enabled_45"):
            self.engine.config["speak_enabled"] = bool(self.speak_enabled_45.get())
        if hasattr(self, "clarify_unknown_var_45"):
            self.engine.config["clarify_unknown_enabled"] = bool(self.clarify_unknown_var_45.get())
        if hasattr(self, "safe_mode_var_45"):
            self.engine.config["safe_mode_enabled"] = bool(self.safe_mode_var_45.get())
        if hasattr(self, "confirm_actions_var_45"):
            self.engine.config["confirm_risky_actions"] = bool(self.confirm_actions_var_45.get())
        self.engine.save_config()
        if hasattr(self, "update_screen_status_45"):
            self.update_screen_status_45()
    except Exception as e:
        try: self.add_log(f"Помилка збереження налаштувань 4.5: {e}")
        except Exception: pass
JarvisApp.sync_settings_from_ui = _sync_settings_from_ui_45

_OLD_HANDLE_RESULT_45 = JarvisApp.handle_result
# _handle_result_45() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _handle_result_45(self, result: CommandResult):
    _OLD_HANDLE_RESULT_45(self, result)
    try:
        if self.engine.config.pop("__open_mini_window", False):
            self.open_mini_mode_45()
            self.engine.save_config()
        if self.engine.config.pop("__close_mini_window", False):
            if hasattr(self, "mini_window_45") and self.mini_window_45.winfo_exists():
                self.mini_window_45.destroy()
            self.engine.save_config()
        if hasattr(self, "refresh_analytics_45"):
            self.refresh_analytics_45()
        if hasattr(self, "update_screen_status_45"):
            self.update_screen_status_45()
    except Exception:
        pass
JarvisApp.handle_result = _handle_result_45

JARVIS_46_VERSION = "4.6 Language + Voice Separate"

JARVIS_46_LANGUAGES = {
    "Українська": {
        "stt": "uk-UA",
        "voices": {
            "Чоловічий — Ostap": "uk-UA-OstapNeural",
        },
    }
}

# _j46_language_by_voice() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j46_language_by_voice(voice_id: str) -> str:
    for lang, data in JARVIS_46_LANGUAGES.items():
        if voice_id in data["voices"].values():
            return lang
    return "Українська"

# _j46_voice_title_by_id() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j46_voice_title_by_id(lang: str, voice_id: str) -> str:
    voices = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])["voices"]
    for title, vid in voices.items():
        if vid == voice_id:
            return title
    return next(iter(voices.keys()))

_OLD_LOAD_CONFIG_46 = JarvisEngine.load_config
# _load_config_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _load_config_46(self) -> Dict:
    cfg = _OLD_LOAD_CONFIG_46(self)
    cfg.setdefault("voice_language_ui", _j46_language_by_voice(str(cfg.get("edge_tts_voice", "uk-UA-OstapNeural"))))
    cfg.setdefault("speech_language", cfg.get("stt_language_ui", "uk-UA"))
    cfg.setdefault("stt_language_ui", cfg.get("speech_language", "uk-UA"))
    cfg.setdefault("edge_tts_voice", "uk-UA-OstapNeural")
    cfg.setdefault("speak_enabled", True)
    cfg.setdefault("tts_rate", "+0%")
    return cfg
JarvisEngine.load_config = _load_config_46

_OLD_EXECUTE_INNER_46 = JarvisEngine._execute_inner
# _execute_inner_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_46(self, raw_text: str, text: str) -> CommandResult:
    t = _j45_norm(raw_text or text)

    if any(x in t for x in ["український голос Ostap", "українська голос Ostap", "голос остап", ("po"+"lina"), "остап"]):
        self.config["voice_language_ui"] = "Українська"
        self.config["stt_language_ui"] = "uk-UA"
        self.config["speech_language"] = "uk-UA"
        self.config["edge_tts_voice"] = "uk-UA-OstapNeural"
        self.save_config()
        return CommandResult(True, "У цій версії використовується український голос Ostap.")

    if any(x in t for x in ["український чоловічий голос", "українська чоловічий голос", "голос остап", "ostap", "остап"]):
        self.config["voice_language_ui"] = "Українська"
        self.config["stt_language_ui"] = "uk-UA"
        self.config["speech_language"] = "uk-UA"
        self.config["edge_tts_voice"] = "uk-UA-OstapNeural"
        self.save_config()
        return CommandResult(True, "Встановлено український чоловічий голос Ostap.")

    if any(x in t for x in ["говори українською", "українська мова", "перейди на українську"]):
        self.config["voice_language_ui"] = "Українська"
        self.config["stt_language_ui"] = "uk-UA"
        self.config["speech_language"] = "uk-UA"
        if str(self.config.get("edge_tts_voice", "")).split("-")[0:2] != ["uk", "UA"]:
            self.config["edge_tts_voice"] = "uk-UA-OstapNeural"
        self.save_config()
        return CommandResult(True, "Українську мову встановлено.")

    if any(x in t for x in ["говори російською", "русский язык", "перейди на русский"]):
        self.config["voice_language_ui"] = "Русский"
        self.config["stt_language_ui"] = "ru-RU"
        self.config["speech_language"] = "ru-RU"
        self.config["edge_tts_voice"] = "ru-RU-DmitryNeural"
        self.save_config()
        return CommandResult(True, "Русский язык установлен.")

    if any(x in t for x in ["speak english", "говори английским", "англійська мова"]):
        self.config["voice_language_ui"] = "English"
        self.config["stt_language_ui"] = "en-US"
        self.config["speech_language"] = "en-US"
        self.config["edge_tts_voice"] = "en-US-GuyNeural"
        self.save_config()
        return CommandResult(True, "English language has been selected.")

    return _OLD_EXECUTE_INNER_46(self, raw_text, text)
JarvisEngine._execute_inner = _execute_inner_46

_OLD_BUILD_UI_46 = JarvisApp._build_ui
# _build_ui_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_46(self):
    _OLD_BUILD_UI_46(self)
    try:

        if hasattr(self, "tab_voice_45"):
            try:
                self.notebook.forget(self.tab_voice_45)
            except Exception:
                pass

        self.tab_voice_46 = tk.Frame(self.notebook, bg=self.COLORS.get("card", "#0b1224"))

        try:
            self.notebook.insert(1, self.tab_voice_46, text="🗣 Мова і голос")
        except Exception:
            self.notebook.add(self.tab_voice_46, text="🗣 Мова і голос")

        root = tk.Frame(self.tab_voice_46, bg=self.COLORS.get("card", "#0b1224"))
        root.pack(fill="both", expand=True, padx=18, pady=18)

        _j45_simple_label(root, "Мова і голос Джарвіса", 18, "#22d3ee", True).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 8))
        _j45_simple_label(root, "Тут мова вибирається окремо, а голос окремо. Для української використовується чоловічий голос Ostap.", 10, "#8aa7bd").grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 16))

        current_voice = str(self.engine.config.get("edge_tts_voice", "uk-UA-OstapNeural"))
        current_lang = str(self.engine.config.get("voice_language_ui", _j46_language_by_voice(current_voice)))
        if current_lang not in JARVIS_46_LANGUAGES:
            current_lang = _j46_language_by_voice(current_voice)

        self.voice_language_46 = tk.StringVar(value=current_lang)
        self.stt_language_46 = tk.StringVar(value=str(self.engine.config.get("stt_language_ui", JARVIS_46_LANGUAGES[current_lang]["stt"])))
        self.voice_title_46 = tk.StringVar(value=_j46_voice_title_by_id(current_lang, current_voice))
        self.voice_id_preview_46 = tk.StringVar(value=current_voice)
        self.tts_rate_choice_46 = tk.StringVar(value=str(self.engine.config.get("tts_rate", "+0%")))
        self.speak_enabled_46 = tk.BooleanVar(value=bool(self.engine.config.get("speak_enabled", True)))
        self.speak_ai_enabled_46 = tk.BooleanVar(value=bool(self.engine.config.get("speak_ai_answers", False)))

        # _label() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def _label(row, txt):
            tk.Label(root, text=txt, bg=self.COLORS.get("card", "#0b1224"), fg="#d7efff", font=("Segoe UI", 11, "bold")).grid(row=row, column=0, sticky="w", pady=7, padx=(0, 12))

        _label(2, "Мова інтерпретації")
        lang_box = ttk.Combobox(root, textvariable=self.voice_language_46, values=list(JARVIS_46_LANGUAGES.keys()), state="readonly", width=24)
        lang_box.grid(row=2, column=1, sticky="w", pady=7)

        _label(3, "Мова розпізнавання")
        ttk.Combobox(root, textvariable=self.stt_language_46, values=[v["stt"] for v in JARVIS_46_LANGUAGES.values()], state="readonly", width=24).grid(row=3, column=1, sticky="w", pady=7)

        _label(4, "Голос")
        self.voice_box_46 = ttk.Combobox(root, textvariable=self.voice_title_46, values=list(JARVIS_46_LANGUAGES[current_lang]["voices"].keys()), state="readonly", width=24)
        self.voice_box_46.grid(row=4, column=1, sticky="w", pady=7)

        _label(5, "Технічна назва голосу")
        tk.Label(root, textvariable=self.voice_id_preview_46, bg="#020617", fg="#a7f3d0", font=("Consolas", 10), padx=10, pady=6).grid(row=5, column=1, sticky="w", pady=7)

        _label(6, "Швидкість відповіді")
        ttk.Combobox(root, textvariable=self.tts_rate_choice_46, values=["-40%", "-30%", "-20%", "-10%", "+0%", "+10%", "+20%", "+30%", "+40%"], state="readonly", width=12).grid(row=6, column=1, sticky="w", pady=7)

        ttk.Checkbutton(root, text="Голосова відповідь увімкнена", variable=self.speak_enabled_46, command=self.sync_settings_from_ui).grid(row=7, column=0, columnspan=2, sticky="w", pady=(12, 4))
        ttk.Checkbutton(root, text="Озвучувати довгі AI-відповіді", variable=self.speak_ai_enabled_46, command=self.sync_settings_from_ui).grid(row=8, column=0, columnspan=2, sticky="w", pady=4)

        btns = tk.Frame(root, bg=self.COLORS.get("card", "#0b1224"))
        btns.grid(row=9, column=0, columnspan=3, sticky="w", pady=(16, 8))
        ttk.Button(btns, text="Зберегти", command=self.sync_settings_from_ui, style="Accent.TButton").pack(side="left", padx=(0, 8))
        ttk.Button(btns, text="Тест голосу", command=self.test_voice_46).pack(side="left", padx=8)
        ttk.Button(btns, text="🇺🇦 Чоловічий UA", command=lambda: self.set_voice_preset_46("Українська", "Чоловічий — Ostap")).pack(side="left", padx=8)

        examples = (
            "Голосові команди:\n"
            "• зміни голос на чоловічий\n"
            "• український чоловічий голос\n"
            "• говори українською / говори російською / speak english\n"
            "• говори повільніше / говори швидше / вимкни озвучку / увімкни озвучку"
        )
        tk.Label(root, text=examples, bg="#020617", fg="#8aa7bd", justify="left", font=("Segoe UI", 10), padx=12, pady=10).grid(row=10, column=0, columnspan=3, sticky="we", pady=(12, 0))

        # _on_lang_change() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def _on_lang_change(event=None):
            lang = self.voice_language_46.get()
            data = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])
            voices = list(data["voices"].keys())
            self.voice_box_46.configure(values=voices)
            self.voice_title_46.set(voices[0])
            self.stt_language_46.set(data["stt"])
            self.voice_id_preview_46.set(data["voices"][voices[0]])
            self.sync_settings_from_ui()

        # _on_voice_change() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
        def _on_voice_change(event=None):
            lang = self.voice_language_46.get()
            voices = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])["voices"]
            self.voice_id_preview_46.set(voices.get(self.voice_title_46.get(), next(iter(voices.values()))))
            self.sync_settings_from_ui()

        lang_box.bind("<<ComboboxSelected>>", _on_lang_change)
        self.voice_box_46.bind("<<ComboboxSelected>>", _on_voice_change)

        self.add_log("Jarvis 4.6: мова і голос розділені. Залишено український чоловічий голос Ostap.")
    except Exception as e:
        try:
            self.add_log(f"Не вдалося додати UI 4.6: {e}")
        except Exception:
            pass
JarvisApp._build_ui = _build_ui_46

# _set_voice_preset_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _set_voice_preset_46(self, lang: str, voice_title: str):
    try:
        data = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])
        self.voice_language_46.set(lang)
        self.stt_language_46.set(data["stt"])
        self.voice_box_46.configure(values=list(data["voices"].keys()))
        self.voice_title_46.set(voice_title)
        self.voice_id_preview_46.set(data["voices"][voice_title])
        self.sync_settings_from_ui()
        self.add_log(f"Голос встановлено: {lang} — {voice_title}")
    except Exception as e:
        self.add_log(f"Не вдалося встановити голос: {e}")
JarvisApp.set_voice_preset_46 = _set_voice_preset_46

# _test_voice_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _test_voice_46(self):
    try:
        self.sync_settings_from_ui()
        self.engine.speak("Привіт. Я Джарвіс, ваш голосовий помічник.", force=True)
        self.add_log("Тест голосу виконано.")
    except Exception as e:
        self.add_log(f"Помилка тесту голосу: {e}")
JarvisApp.test_voice_46 = _test_voice_46

_OLD_SYNC_SETTINGS_46 = JarvisApp.sync_settings_from_ui
# _sync_settings_from_ui_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _sync_settings_from_ui_46(self):
    try:
        _OLD_SYNC_SETTINGS_46(self)
    except Exception:
        pass
    try:
        if hasattr(self, "voice_language_46"):
            lang = self.voice_language_46.get()
            data = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])
            self.engine.config["voice_language_ui"] = lang
            self.engine.config["stt_language_ui"] = self.stt_language_46.get() or data["stt"]
            self.engine.config["speech_language"] = self.stt_language_46.get() or data["stt"]
            title = self.voice_title_46.get()
            voice_id = data["voices"].get(title, next(iter(data["voices"].values())))
            self.engine.config["edge_tts_voice"] = voice_id
            self.voice_id_preview_46.set(voice_id)
        if hasattr(self, "tts_rate_choice_46"):
            self.engine.config["tts_rate"] = self.tts_rate_choice_46.get()
        if hasattr(self, "speak_enabled_46"):
            self.engine.config["speak_enabled"] = bool(self.speak_enabled_46.get())
        if hasattr(self, "speak_ai_enabled_46"):
            self.engine.config["speak_ai_answers"] = bool(self.speak_ai_enabled_46.get())
        self.engine.save_config()
    except Exception as e:
        try:
            self.add_log(f"Помилка збереження мови/голосу 4.6: {e}")
        except Exception:
            pass
JarvisApp.sync_settings_from_ui = _sync_settings_from_ui_46

# BaseJarvisApp — зберігає попередній клас інтерфейсу, щоб нижче розширити його новим оформленням.
BaseJarvisApp = JarvisApp

# Клас ModernJarvisApp — окрема частина програми, яка відповідає за свою ділянку роботи.
class ModernJarvisApp(BaseJarvisApp):
    # _build_style() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("Card.TFrame", background=CARD)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("TLabel", background=BG, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("Muted.TLabel", background=BG, foreground=MUTED, font=("Segoe UI", 9))
        style.configure("Card.TLabel", background=CARD, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("CardMuted.TLabel", background=CARD, foreground=MUTED, font=("Segoe UI", 9))
        style.configure("Title.TLabel", background=BG, foreground="#ffffff", font=("Segoe UI", 28, "bold"))
        style.configure("Hero.TLabel", background=CARD, foreground="#ffffff", font=("Segoe UI", 30, "bold"))
        style.configure("Subtitle.TLabel", background=CARD, foreground=MUTED, font=("Segoe UI", 11))
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(12, 8), background=CARD2, foreground=TEXT, borderwidth=0)
        style.map("TButton", background=[("active", ACCENT2)], foreground=[("active", "white")])
        style.configure("Accent.TButton", background=ACCENT2, foreground="white", borderwidth=0)
        style.map("Accent.TButton", background=[("active", ACCENT)])
        style.configure("Danger.TButton", background="#7f1d1d", foreground="white", borderwidth=0)
        style.configure("Green.TButton", background="#14532d", foreground="white", borderwidth=0)
        style.configure("TCheckbutton", background=CARD, foreground=TEXT, font=("Segoe UI", 10))
        style.map("TCheckbutton", background=[("active", CARD)], foreground=[("active", "white")])
        style.configure("TCombobox", fieldbackground="#0b1022", background=CARD2, foreground=TEXT, arrowcolor=TEXT)
        style.configure("Horizontal.TScale", background=CARD, troughcolor="#0b1022")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL, foreground=MUTED, padding=(16, 10), font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", CARD)], foreground=[("selected", ACCENT)])

    # _build_ui() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_ui(self) -> None:
        self.title("Джарвіс")
        self.geometry("1280x820")
        self.minsize(1120, 720)
        self.configure(bg=BG)
        self.stats = {"ok": 0, "fail": 0, "voice": 0, "commands": 0}

        root = ttk.Frame(self)
        root.pack(fill="both", expand=True)

        self._build_topbar(root)

        main = ttk.Frame(root)
        main.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        self.notebook = ttk.Notebook(main)
        self.notebook.pack(fill="both", expand=True)

        self.tab_home = self._tab("Головна")
        self.tab_chat = self._tab("Чат")
        self.tab_commands = self._tab("Команди")
        self.tab_voice = self._tab("Мова і голос")
        self.tab_mouse = self._tab("Миша")
        self.tab_understand = self._tab("Розуміння")
        self.tab_screen = self._tab("Скріншот")
        self.tab_analytics = self._tab("Аналітика")
        self.tab_settings = self._tab("Налаштування")

        self._build_home_tab()
        self._build_chat_tab()
        self._build_commands_tab()
        self._build_voice_tab()
        self._build_mouse_tab()
        self._build_understanding_tab()
        self._build_screen_tab()
        self._build_analytics_tab()
        self._build_settings_tab()
        self._build_bottom_chat(root)

        self.add_log("Джарвіс запущений. Сучасний інтерфейс активний.")
        self.add_log("Мови та голоси тепер налаштовуються окремо. Український голос: Ostap.")

    # _tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _tab(self, name: str):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text=name)
        return frame

    # _build_topbar() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_topbar(self, parent):
        top = ttk.Frame(parent, style="Panel.TFrame")
        top.pack(fill="x", padx=18, pady=18)
        left = ttk.Frame(top, style="Panel.TFrame")
        left.pack(side="left", fill="x", expand=True, padx=18, pady=12)
        tk.Label(left, text="ДЖАРВІС", bg=PANEL, fg="#ffffff", font=("Segoe UI", 26, "bold")).pack(anchor="w")
        tk.Label(left, text="Ваш голосовий AI-помічник для керування комп'ютером", bg=PANEL, fg=MUTED, font=("Segoe UI", 11)).pack(anchor="w")

        right = ttk.Frame(top, style="Panel.TFrame")
        right.pack(side="right", padx=18, pady=12)
        self.status_var = tk.StringVar(value="● Підключено • система готова")
        tk.Label(right, textvariable=self.status_var, bg=PANEL, fg=GREEN, font=("Segoe UI", 10, "bold")).pack(anchor="e", pady=(0, 8))
        ttk.Button(right, text="Слухати", style="Accent.TButton", command=self.start_voice).pack(side="left", padx=4)
        ttk.Button(right, text="Стоп", command=self.stop_voice).pack(side="left", padx=4)
        ttk.Button(right, text="Налаштування", command=lambda: self.notebook.select(self.tab_settings)).pack(side="left", padx=4)

    # _card() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _card(self, parent, title=None, subtitle=None):
        card = ttk.Frame(parent, style="Card.TFrame")
        if title:
            tk.Label(card, text=title, bg=CARD, fg="#ffffff", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=18, pady=(16, 2))
        if subtitle:
            tk.Label(card, text=subtitle, bg=CARD, fg=MUTED, font=("Segoe UI", 9), wraplength=520, justify="left").pack(anchor="w", padx=18, pady=(0, 10))
        return card

    # _build_home_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_home_tab(self):
        self.tab_home.columnconfigure(0, weight=2)
        self.tab_home.columnconfigure(1, weight=1)
        self.tab_home.rowconfigure(0, weight=1)

        hero = self._card(self.tab_home)
        hero.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=12)
        orb = tk.Canvas(hero, width=360, height=220, bg=CARD, highlightthickness=0)
        orb.pack(pady=(32, 8))
        self._draw_orb(orb, 180, 105)
        tk.Label(hero, text="ДЖАРВІС", bg=CARD, fg="#ffffff", font=("Segoe UI", 40, "bold")).pack()
        tk.Label(hero, text="Ваш віртуальний голосовий AI-помічник", bg=CARD, fg=ACCENT, font=("Segoe UI", 13)).pack(pady=(0, 18))

        hero_buttons = ttk.Frame(hero, style="Card.TFrame")
        hero_buttons.pack(pady=6)
        ttk.Button(hero_buttons, text="💬 Чат", command=lambda: self.notebook.select(self.tab_chat)).pack(side="left", padx=6)
        ttk.Button(hero_buttons, text="Слухати", style="Accent.TButton", command=self.start_voice).pack(side="left", padx=6)

        quick = self._card(self.tab_home, "Швидкі дії", "Натисни кнопку або скажи команду голосом.")
        quick.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=12)
        actions = [
            ("Відкрити YouTube", "відкрий YouTube"),
            ("Відкрити Google", "відкрий Google"),
            ("Напиши в блокноті", "напиши в блокноті: завтра захист диплома"),
            ("Калькулятор", "відкрий калькулятор"),
            ("Знайди в Google", "знайди в Google курс долара"),
            ("Знайди на YouTube", "знайди на YouTube музика для навчання"),
            ("Зроби скріншот", "зроби скріншот"),
            ("Аналітика", "покажи аналітику"),
        ]
        for text, cmd in actions:
            ttk.Button(quick, text=text, command=lambda c=cmd: self.quick(c)).pack(fill="x", padx=18, pady=5)

    # _draw_orb() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _draw_orb(self, canvas, x, y):
        for r, color in [(95, "#1d4ed8"), (76, "#0ea5e9"), (56, "#38bdf8"), (35, "#67e8f9")]:
            canvas.create_oval(x-r, y-r, x+r, y+r, outline=color, width=2)
        for i in range(0, 360, 30):
            # import math — підключає модуль math для роботи програми.
            import math
            a=math.radians(i)
            canvas.create_line(x+80*math.cos(a), y+80*math.sin(a), x+98*math.cos(a), y+98*math.sin(a), fill=ACCENT, width=1)
        canvas.create_oval(x-42, y-42, x+42, y+42, fill="#08111f", outline=ACCENT, width=2)
        canvas.create_oval(x-24, y-8, x-8, y+8, fill=ACCENT, outline="")
        canvas.create_oval(x+8, y-8, x+24, y+8, fill=ACCENT, outline="")
        canvas.create_arc(x-22, y-10, x+22, y+32, start=200, extent=140, style="arc", outline="#dbeafe", width=2)

    # _build_chat_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_chat_tab(self):
        self.tab_chat.rowconfigure(0, weight=1)
        self.tab_chat.columnconfigure(0, weight=1)
        card = self._card(self.tab_chat, "Чат і журнал", "Тут видно, що почув Джарвіс, що він виконав і які відповіді дав.")
        card.grid(row=0, column=0, sticky="nsew", padx=12, pady=12)
        self.log_box = tk.Text(card, bg="#050816", fg="#dbeafe", insertbackground="white", relief="flat", font=("Consolas", 10), wrap="word")
        self.log_box.pack(fill="both", expand=True, padx=18, pady=(4, 18))

    # _build_commands_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_commands_tab(self):
        grid = ttk.Frame(self.tab_commands)
        grid.pack(fill="both", expand=True, padx=12, pady=12)
        for i in range(3): grid.columnconfigure(i, weight=1)
        groups = [
            ("Сайти і пошук", [("Відкрити YouTube", "відкрий ютуб"), ("Відкрити Google", "відкрий google"), ("Знайди на YouTube", "знайди на YouTube Python урок"), ("Знайди в Google", "знайди в Google погода")]),
            ("Система", [("Блокнот", "відкрий блокнот"), ("Напиши в блокноті", "напиши в блокноті: це тест Джарвіса"), ("Калькулятор", "відкрий калькулятор"), ("Скріншот", "зроби скріншот")]),
            ("Допомога", [("Не зрозумів — уточни", "увімкни уточнення команд"), ("Що ти вмієш", "що ти вмієш")]),
        ]
        for col,(title,items) in enumerate(groups):
            c = self._card(grid, title)
            c.grid(row=0, column=col, sticky="nsew", padx=8, pady=8)
            for text, cmd in items:
                ttk.Button(c, text=text, command=lambda c=cmd: self.quick(c)).pack(fill="x", padx=18, pady=6)

    # _build_voice_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_voice_tab(self):
        card = self._card(self.tab_voice, "Мова і голос", "Мова розпізнавання налаштовується окремо від голосу озвучення.")
        card.pack(fill="both", expand=True, padx=12, pady=12)
        form = ttk.Frame(card, style="Card.TFrame")
        form.pack(fill="x", padx=18, pady=12)
        form.columnconfigure(1, weight=1)

        saved_lang = self.engine.config.get("voice_language_ui", "Українська")
        if saved_lang not in JARVIS_46_LANGUAGES:
            saved_lang = "Українська"
        voices = JARVIS_46_LANGUAGES[saved_lang]["voices"]
        saved_voice = next((name for name, vid in voices.items() if vid == self.engine.config.get("edge_tts_voice")), "Чоловічий — Ostap")

        self.voice_language_46 = tk.StringVar(value=saved_lang)
        self.stt_language_46 = tk.StringVar(value=self.engine.config.get("speech_language", JARVIS_46_LANGUAGES[saved_lang]["stt"]))
        self.voice_title_46 = tk.StringVar(value=saved_voice)
        self.voice_id_preview_46 = tk.StringVar(value=voices.get(saved_voice, next(iter(voices.values()))))
        self.tts_rate_choice_46 = tk.StringVar(value=self.engine.config.get("tts_rate", "+0%"))
        self.speak_enabled_46 = tk.BooleanVar(value=bool(self.engine.config.get("speak_enabled", True)))
        self.speak_ai_enabled_46 = tk.BooleanVar(value=bool(self.engine.config.get("speak_ai_answers", False)))

        self._row_combo(form, 0, "Мова інтерфейсу/голосу", self.voice_language_46, list(JARVIS_46_LANGUAGES.keys()), self._on_lang_change)
        self._row_combo(form, 1, "Голос", self.voice_title_46, list(voices.keys()), self._on_voice_change)
        self._row_entry(form, 2, "Мова розпізнавання", self.stt_language_46)
        self._row_combo(form, 3, "Швидкість мовлення", self.tts_rate_choice_46, ["-40%", "-25%", "-10%", "+0%", "+10%", "+20%", "+35%"], self.sync_settings_from_ui)
        self._row_entry(form, 4, "ID голосу", self.voice_id_preview_46)
        ttk.Checkbutton(form, text="Увімкнути озвучення коротких відповідей", variable=self.speak_enabled_46, command=self.sync_settings_from_ui).grid(row=5, column=1, sticky="w", pady=8)
        ttk.Checkbutton(form, text="Озвучувати довгі AI-відповіді", variable=self.speak_ai_enabled_46, command=self.sync_settings_from_ui).grid(row=6, column=1, sticky="w", pady=4)

        buttons = ttk.Frame(card, style="Card.TFrame")
        buttons.pack(fill="x", padx=18, pady=10)
        ttk.Button(buttons, text="Чоловічий UA — Ostap", command=lambda: self.set_voice_preset_46("Українська", "Чоловічий — Ostap")).pack(side="left", padx=5)
        ttk.Button(buttons, text="Тест голосу", style="Accent.TButton", command=self.test_voice_46).pack(side="left", padx=5)
        ttk.Button(buttons, text="Зберегти", command=self.sync_settings_from_ui).pack(side="left", padx=5)

    # _row_combo() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _row_combo(self, parent, row, label, var, values, cmd=None):
        tk.Label(parent, text=label, bg=CARD, fg=TEXT, font=("Segoe UI", 10, "bold")).grid(row=row, column=0, sticky="w", pady=8, padx=(0,14))
        cb = ttk.Combobox(parent, textvariable=var, values=values, state="readonly")
        cb.grid(row=row, column=1, sticky="ew", pady=8)
        if cmd: cb.bind("<<ComboboxSelected>>", lambda e: cmd())
        return cb

    # _row_entry() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _row_entry(self, parent, row, label, var):
        tk.Label(parent, text=label, bg=CARD, fg=TEXT, font=("Segoe UI", 10, "bold")).grid(row=row, column=0, sticky="w", pady=8, padx=(0,14))
        ent = tk.Entry(parent, textvariable=var, bg="#050816", fg=TEXT, insertbackground="white", relief="flat", font=("Segoe UI", 10))
        ent.grid(row=row, column=1, sticky="ew", pady=8, ipady=7)
        return ent

    # _on_lang_change() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _on_lang_change(self):
        lang = self.voice_language_46.get()
        data = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])
        voices = list(data["voices"].keys())
        self.voice_title_46.set(voices[0])
        self.voice_id_preview_46.set(data["voices"][voices[0]])
        self.stt_language_46.set(data["stt"])

        for w in self.tab_voice.winfo_children():
            pass
        self.sync_settings_from_ui()
        self.add_log(f"Мову змінено на: {lang}")

    # _on_voice_change() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _on_voice_change(self):
        lang = self.voice_language_46.get()
        voices = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])["voices"]
        self.voice_id_preview_46.set(voices.get(self.voice_title_46.get(), next(iter(voices.values()))))
        self.sync_settings_from_ui()
        self.add_log(f"Голос змінено: {self.voice_title_46.get()}")

    # _build_mouse_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_mouse_tab(self):
        card = self._card(self.tab_mouse, "Миша", "Окремі налаштування руху курсора і прокрутки.")
        card.pack(fill="both", expand=True, padx=12, pady=12)
        self.mouse_lr_var = tk.IntVar(value=int(self.engine.config.get("mouse_step_lr", self.engine.config.get("mouse_step", 220))))
        self.mouse_ud_var = tk.IntVar(value=int(self.engine.config.get("mouse_step_ud", self.engine.config.get("mouse_step", 220))))
        self.scroll_down_var = tk.IntVar(value=int(self.engine.config.get("scroll_down_step", self.engine.config.get("scroll_step", 7))))
        self.scroll_up_var = tk.IntVar(value=int(self.engine.config.get("scroll_up_step", self.engine.config.get("scroll_step", 7))))
        self.mouse_duration_var = tk.DoubleVar(value=float(self.engine.config.get("mouse_duration", 0.08)))
        self._slider(card, "Крок вліво / вправо", self.mouse_lr_var, 50, 800)
        self._slider(card, "Крок вгору / вниз", self.mouse_ud_var, 50, 800)
        self._slider(card, "Прокрутка вниз", self.scroll_down_var, 1, 30)
        self._slider(card, "Прокрутка вгору", self.scroll_up_var, 1, 30)
        ttk.Button(card, text="Зберегти налаштування миші", style="Accent.TButton", command=self.save_mouse_settings).pack(anchor="w", padx=18, pady=16)

    # _slider() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _slider(self, parent, label, var, frm, to):
        row = ttk.Frame(parent, style="Card.TFrame")
        row.pack(fill="x", padx=18, pady=10)
        tk.Label(row, text=label, bg=CARD, fg=TEXT, font=("Segoe UI", 10, "bold")).pack(anchor="w")
        ttk.Scale(row, from_=frm, to=to, variable=var, orient="horizontal").pack(fill="x", pady=4)
        tk.Label(row, textvariable=var, bg=CARD, fg=ACCENT).pack(anchor="e")

    # _build_understanding_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_understanding_tab(self):
        card = self._card(self.tab_understand, "Розуміння команд", "Налаштування, які допомагають Джарвісу краще розуміти неточні фрази.")
        card.pack(fill="both", expand=True, padx=12, pady=12)
        self.smart_mode_var = tk.BooleanVar(value=bool(self.engine.config.get("smart_understanding", True)))
        self.ollama_intent_var = tk.BooleanVar(value=bool(self.engine.config.get("ollama_intent_enabled", True)))
        self.autolearn_var = tk.BooleanVar(value=bool(self.engine.config.get("auto_learning_enabled", True)))
        self.clarify_var = tk.BooleanVar(value=bool(self.engine.config.get("clarify_when_unsure", True)))
        for text, var in [
            ("Увімкнути Smart Understanding", self.smart_mode_var),
            ("Використовувати Ollama для складних фраз", self.ollama_intent_var),
            ("Самонавчання команд", self.autolearn_var),
            ("Якщо не зрозумів — уточнювати", self.clarify_var),
        ]:
            ttk.Checkbutton(card, text=text, variable=var, command=self.save_understanding_settings).pack(anchor="w", padx=18, pady=8)
        self.confidence_var = tk.DoubleVar(value=float(self.engine.config.get("confidence_threshold", 0.58)))
        self._slider(card, "Чутливість розпізнавання", self.confidence_var, 0.35, 0.9)
        ttk.Button(card, text="Зберегти", style="Accent.TButton", command=self.save_understanding_settings).pack(anchor="w", padx=18, pady=14)

    # _build_screen_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_screen_tab(self):
        card = self._card(self.tab_screen, "Екран і контекст", "Користувач сам вирішує, чи може Джарвіс аналізувати екран.")
        card.pack(fill="both", expand=True, padx=12, pady=12)
        self.screen_enabled_var = tk.BooleanVar(value=bool(self.engine.config.get("screen_vision_enabled", False)))
        ttk.Checkbutton(card, text="👁 Бачення екрана увімкнено", variable=self.screen_enabled_var, command=self.save_screen_settings).pack(anchor="w", padx=18, pady=12)
        buttons = ttk.Frame(card, style="Card.TFrame")
        buttons.pack(fill="x", padx=18, pady=8)
        ttk.Button(buttons, text="Увімкни бачення екрана", command=lambda: self.quick("увімкни бачення екрана")).pack(side="left", padx=5)
        ttk.Button(buttons, text="Вимкни бачення екрана", command=lambda: self.quick("вимкни бачення екрана")).pack(side="left", padx=5)
        ttk.Button(buttons, text="Що на екрані", command=lambda: self.quick("що на екрані")).pack(side="left", padx=5)
        ttk.Button(buttons, text="Проаналізуй екран", command=lambda: self.quick("проаналізуй екран")).pack(side="left", padx=5)
        ttk.Button(buttons, text="Зроби скріншот", command=lambda: self.quick("зроби скріншот")).pack(side="left", padx=5)

    # _build_analytics_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_analytics_tab(self):
        card = self._card(self.tab_analytics, "Аналітика", "Лічильники команд і експорт історії для дипломного тестування.")
        card.pack(fill="both", expand=True, padx=12, pady=12)
        self.analytics_text = tk.Text(card, bg="#050816", fg="#dbeafe", relief="flat", font=("Consolas", 11), height=14)
        self.analytics_text.pack(fill="both", expand=True, padx=18, pady=12)
        ttk.Button(card, text="Оновити аналітику", command=self.refresh_analytics).pack(side="left", padx=18, pady=12)
        ttk.Button(card, text="Експортувати історію команд", style="Accent.TButton", command=self.export_history).pack(side="left", padx=6, pady=12)
        self.refresh_analytics()

    # _build_settings_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_settings_tab(self):
        card = self._card(self.tab_settings, "Налаштування", "Основні параметри системи та підключення Ollama.")
        card.pack(fill="both", expand=True, padx=12, pady=12)
        self.browser_var = tk.StringVar(value=self.engine.config.get("preferred_browser", "Opera GX"))
        self.model_var = tk.StringVar(value=self.engine.config.get("ollama_model", "gemma3:1b"))
        self.speak_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_enabled", True)))
        self.speak_ai_var = tk.BooleanVar(value=bool(self.engine.config.get("speak_ai_answers", False)))
        form = ttk.Frame(card, style="Card.TFrame")
        form.pack(fill="x", padx=18, pady=12)
        form.columnconfigure(1, weight=1)
        self._row_combo(form, 0, "Основний браузер", self.browser_var, ["Opera GX", "Chrome", "Edge", "Firefox", "Brave"], self.sync_settings_from_ui)
        self._row_entry(form, 1, "Модель Ollama", self.model_var)
        b = ttk.Frame(card, style="Card.TFrame")
        b.pack(fill="x", padx=18, pady=12)
        ttk.Button(b, text="Перевірити Ollama", command=self.check_ollama_button).pack(side="left", padx=5)
        ttk.Button(b, text="Зберегти", style="Accent.TButton", command=self.save_general_settings).pack(side="left", padx=5)

    # _build_bottom_chat() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _build_bottom_chat(self, parent):
        bottom = ttk.Frame(parent, style="Panel.TFrame")
        bottom.pack(fill="x", padx=18, pady=(0, 18))
        self.command_var = tk.StringVar()
        entry = tk.Entry(bottom, textvariable=self.command_var, bg="#050816", fg=TEXT, insertbackground="white", relief="flat", font=("Segoe UI", 12))
        entry.pack(side="left", fill="x", expand=True, padx=14, pady=12, ipady=10)
        entry.bind("<Return>", lambda e: self.run_command())
        self.command_entry = entry
        ttk.Button(bottom, text="Виконати", style="Accent.TButton", command=self.run_command).pack(side="left", padx=4)
        ttk.Button(bottom, text="Слухати", command=self.start_voice).pack(side="left", padx=4)
        ttk.Button(bottom, text="Стоп", command=self.stop_voice).pack(side="left", padx=(4,14))

    # sync_settings_from_ui() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def sync_settings_from_ui(self) -> None:
        try:
            if hasattr(self, "browser_var"):
                self.engine.config["preferred_browser"] = self.browser_var.get().strip() or "Opera GX"
            if hasattr(self, "model_var"):
                self.engine.config["ollama_model"] = self.model_var.get().strip() or "gemma3:1b"
            if hasattr(self, "speak_var"):
                self.engine.config["speak_enabled"] = bool(self.speak_var.get())
            if hasattr(self, "speak_ai_var"):
                self.engine.config["speak_ai_answers"] = bool(self.speak_ai_var.get())
            if hasattr(self, "voice_language_46"):
                lang = self.voice_language_46.get()
                data = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])
                self.engine.config["voice_language_ui"] = lang
                self.engine.config["speech_language"] = self.stt_language_46.get() or data["stt"]
                title = self.voice_title_46.get()
                voice_id = data["voices"].get(title, next(iter(data["voices"].values())))
                self.engine.config["edge_tts_voice"] = voice_id
                self.voice_id_preview_46.set(voice_id)
                self.engine.config["tts_rate"] = self.tts_rate_choice_46.get()
                self.engine.config["speak_enabled"] = bool(self.speak_enabled_46.get())
                self.engine.config["speak_ai_answers"] = bool(self.speak_ai_enabled_46.get())
            self.engine.save_config()
        except Exception as e:
            try: self.add_log(f"Помилка збереження налаштувань: {e}")
            except Exception: pass

    # save_mouse_settings() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def save_mouse_settings(self):
        self.engine.config["mouse_step_lr"] = int(self.mouse_lr_var.get())
        self.engine.config["mouse_step_ud"] = int(self.mouse_ud_var.get())
        self.engine.config["mouse_step"] = int(self.mouse_lr_var.get())
        self.engine.config["scroll_down_step"] = int(self.scroll_down_var.get())
        self.engine.config["scroll_up_step"] = int(self.scroll_up_var.get())
        self.engine.config["scroll_step"] = int(self.scroll_down_var.get())
        self.engine.save_config()
        self.add_log("Налаштування миші збережено.")

    # save_understanding_settings() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def save_understanding_settings(self):
        self.engine.config["smart_understanding"] = bool(self.smart_mode_var.get())
        self.engine.config["ollama_intent_enabled"] = bool(self.ollama_intent_var.get())
        self.engine.config["auto_learning_enabled"] = bool(self.autolearn_var.get())
        self.engine.config["clarify_when_unsure"] = bool(self.clarify_var.get())
        self.engine.config["confidence_threshold"] = float(self.confidence_var.get())
        self.engine.save_config()
        self.add_log("Налаштування розуміння команд збережено.")

    # save_screen_settings() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def save_screen_settings(self):
        self.engine.config["screen_vision_enabled"] = bool(self.screen_enabled_var.get())
        self.engine.save_config()
        self.add_log("Бачення екрана: " + ("увімкнено" if self.screen_enabled_var.get() else "вимкнено"))

    # save_general_settings() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def save_general_settings(self):
        self.sync_settings_from_ui()
        if hasattr(self, "safe_mode_var"):
            self.engine.config["safe_mode"] = bool(self.safe_mode_var.get())
        if hasattr(self, "confirm_mode_var"):
            self.engine.config["confirm_actions"] = bool(self.confirm_mode_var.get())
        if hasattr(self, "mini_mode_var"):
            self.attributes("-topmost", bool(self.mini_mode_var.get()))
            if self.mini_mode_var.get():
                self.geometry("760x520")
        self.engine.save_config()
        self.add_log("Основні налаштування збережено.")

    # set_voice_preset_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def set_voice_preset_46(self, lang: str, voice_title: str):
        try:
            data = JARVIS_46_LANGUAGES.get(lang, JARVIS_46_LANGUAGES["Українська"])
            self.voice_language_46.set(lang)
            self.stt_language_46.set(data["stt"])
            self.voice_title_46.set(voice_title)
            self.voice_id_preview_46.set(data["voices"][voice_title])
            self.sync_settings_from_ui()
            self.add_log(f"Голос встановлено: {lang} — {voice_title}")
        except Exception as e:
            self.add_log(f"Не вдалося встановити голос: {e}")

    # test_voice_46() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def test_voice_46(self):
        self.sync_settings_from_ui()
        self.engine.speak("Привіт. Я Джарвіс, ваш голосовий помічник.", force=True)
        self.add_log("Тест голосу виконано.")

    # run_command() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def run_command(self) -> None:
        text = self.command_var.get().strip()
        if not text:
            return
        self.sync_settings_from_ui()
        self.stats["commands"] += 1
        self.add_log(f"Користувач: {text}")
        norm = self.engine.normalize(text)
        command, _, _ = self.engine.match_command(norm)

        direct_words = [
            "відкрий", "запусти", "знайди", "пошук", "клік", "клик",
            "миша", "мишку", "курсор", "вправо", "вліво", "вниз", "вгору",
            "скрол", "прокрути", "введи текст", "напиши в блокноті",
            "зроби скріншот", "увімкни", "вимкни"
        ]
        is_direct = any(x in norm for x in direct_words)
        if command == "screen" or (not is_direct and (command is None or command == "ai_help")):
            self.ask_ai_async(text)
            return
        try:
            result = self.engine.execute(text)
        except Exception as e:
            result = CommandResult(False, f"Помилка виконання команди: {e}", speak=False)
        self.handle_result(result)
        self.refresh_analytics()

    # handle_result() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def handle_result(self, result: CommandResult):
        try:
            if result.ok: self.stats["ok"] += 1
            else: self.stats["fail"] += 1
        except Exception:
            pass
        self.set_status(result.message)
        if result.speak:

            threading.Thread(target=lambda: self.engine.speak(result.message), daemon=True).start()
        else:
            self.add_log("Джарвіс: " + result.message)

    # refresh_analytics() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def refresh_analytics(self):
        if not hasattr(self, "analytics_text"): return
        total = self.stats.get("commands", 0)
        ok = self.stats.get("ok", 0)
        fail = self.stats.get("fail", 0)
        text = (
            f"Всього команд у цій сесії: {total}\n"
            f"Успішно: {ok}\n"
            f"Не розпізнано / помилки: {fail}\n"
            f"Поточний голос: {self.engine.config.get('edge_tts_voice', 'uk-UA-OstapNeural')}\n"
            f"Мова розпізнавання: {self.engine.config.get('speech_language', 'uk-UA')}\n"
            f"Ollama модель: {self.engine.config.get('ollama_model', 'gemma3:1b')}\n"
            f"Бачення екрана: {'увімкнено' if self.engine.config.get('screen_vision_enabled') else 'вимкнено'}\n"
            f"Службова функція: {'увімкнено' if self.engine.config.get('safe_mode', True) else 'вимкнено'}\n"
        )
        self.analytics_text.delete("1.0", "end")
        self.analytics_text.insert("end", text)

    # export_history() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def export_history(self):
        try:
            path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text", "*.txt"), ("CSV", "*.csv")], initialfile="jarvis_history_export.txt")
            if not path: return
            content = self.log_box.get("1.0", "end") if hasattr(self, "log_box") else ""
            Path(path).write_text(content, encoding="utf-8")
            self.add_log(f"Історію експортовано: {path}")
        except Exception as e:
            messagebox.showerror("Експорт", str(e))

# _jf_is_bad_vision_text() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_is_bad_vision_text(text: str) -> bool:
    s = str(text or "").strip()
    if not s:
        return True
    low = s.lower()
    if (chr(60) + "unk" + chr(62)) in low or "�" in s:
        return True

    printable = sum(1 for ch in s if ch.isprintable() and (ch.isalnum() or ch.isspace() or ch in ".,;:!?()[]{}-—_+/\\'\"№%$€₴@#"))
    if len(s) > 0 and printable / max(1, len(s)) < 0.55:
        return True

    letters = sum(1 for ch in s if ch.isalpha())
    return letters < 8

# _jf_analyze_screen_fixed() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_analyze_screen_fixed(self, image_path: Path) -> str:
    """Stable screen analysis: resize screenshot, validate Ollama output, return only readable text."""
    model = self.choose_model(True)
    prepared = image_path
    try:
        # from PIL import Image — підключає потрібні класи або функції з бібліотеки.
        from PIL import Image
        img = Image.open(image_path).convert("RGB")

        max_w = 1280
        if img.width > max_w:
            new_h = int(img.height * max_w / img.width)
            img = img.resize((max_w, new_h))
        prepared = image_path.with_name("screen_for_vision.jpg")
        img.save(prepared, "JPEG", quality=88)
    except Exception:
        prepared = image_path

    img64 = base64.b64encode(prepared.read_bytes()).decode("ascii")
    prompt = (
        "Ти модуль бачення екрана голосового асистента Джарвіс. "
        "Опиши УКРАЇНСЬКОЮ, що видно на скріншоті. "
        "Не вигадуй. Якщо текст або об'єкти нечіткі, скажи це. "
        "Структура відповіді: 1) Відкрите вікно; 2) Що видно; 3) Що можна зробити далі. "
        "Відповідай коротко і без службових токенів."
    )
    payload = {
        "model": model,
        "prompt": prompt,
        "images": [img64],
        "stream": False,
        "options": {"temperature": 0.0, "num_predict": 220},
    }
    data = self._request_json("/api/generate", payload=payload)
    answer = str(data.get("response", "")).strip()
    if _jf_is_bad_vision_text(answer):
        return (
            "Скріншот зроблено і збережено як screen.png, але модель екрана Ollama повернула нечитабельну відповідь. "
            "Для нормального аналізу екрана встановіть або перемкніть модель екрана, наприклад: ollama pull llava:7b "
            "або llama3.2-vision:11b. Поточна модель: " + str(model)
        )
    return answer

OllamaAssistant.analyze_screen = _jf_analyze_screen_fixed

# _jf_screen_analyze_fixed() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_screen_analyze_fixed(self) -> CommandResult:
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
        img = pyautogui.screenshot()
        img.save(SCREENSHOT_PATH)
    except Exception as e:
        return CommandResult(False, f"Не вдалося зробити скріншот. Встановіть pyautogui. Деталі: {e}", speak=False)
    try:
        text = self.ai.analyze_screen(SCREENSHOT_PATH)
        return CommandResult(True, text, speak=False)
    except Exception as e:
        return CommandResult(False, "Скріншот збережено як screen.png, але аналіз екрана не спрацював. Перевірте Ollama і модель екрана. Деталі: " + str(e), speak=False)

JarvisEngine.screen_analyze = _jf_screen_analyze_fixed

# _jf_open_mini_window() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_open_mini_window(self):
    try:
        if hasattr(self, "mini_window_45") and self.mini_window_45.winfo_exists():
            self.mini_window_45.lift()
            return
    except Exception:
        pass
    win = tk.Toplevel(self)
    self.mini_window_45 = win
    win.title("Джарвіс")
    win.geometry("360x150+80+80")
    win.configure(bg=PANEL)
    win.attributes("-topmost", True)
    tk.Label(win, text="ДЖАРВІС", bg=PANEL, fg="#ffffff", font=("Segoe UI", 18, "bold")).pack(anchor="w", padx=16, pady=(14, 4))
    tk.Label(win, text="Службове вікно", bg=PANEL, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", padx=16)
    row = tk.Frame(win, bg=PANEL)
    row.pack(fill="x", padx=16, pady=14)
    ttk.Button(row, text="Слухати", style="Accent.TButton", command=self.start_voice).pack(side="left", padx=4)
    ttk.Button(row, text="Стоп", command=self.stop_voice).pack(side="left", padx=4)
    ttk.Button(row, text="Закрити", command=win.destroy).pack(side="right", padx=4)

# _jf_handle_result_fixed() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_handle_result_fixed(self, result: CommandResult):
    try:
        if result.ok:
            self.stats["ok"] = self.stats.get("ok", 0) + 1
        else:
            self.stats["fail"] = self.stats.get("fail", 0) + 1
    except Exception:
        pass
    try:
        if self.engine.config.pop("__open_mini_window", False):
            _jf_open_mini_window(self)
        if self.engine.config.pop("__close_mini_window", False):
            if hasattr(self, "mini_window_45") and self.mini_window_45.winfo_exists():
                self.mini_window_45.destroy()
        self.engine.save_config()
    except Exception as e:
        try:
            self.add_log("Помилка disabled_panelу: " + str(e))
        except Exception:
            pass
    try:
        self.set_status(result.message)
    except Exception:
        pass
    if result.speak:
        threading.Thread(target=lambda: self.engine.speak(result.message), daemon=True).start()
    else:
        self.add_log("Джарвіс: " + result.message)
    try:
        self.refresh_analytics()
    except Exception:
        pass

# _jf_screen_async() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_screen_async(self, text: str):
    if getattr(self, "ai_busy", False):
        self.add_log("AI вже працює. Зачекайте кілька секунд.")
        return
    self.ai_busy = True
    self.set_status("Аналізую екран у фоні…")
    self.add_log("Джарвіс: роблю скріншот і аналізую екран...")
    # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def worker():
        try:
            result = self.engine.execute(text)
        except Exception as e:
            result = CommandResult(False, f"Помилка аналізу екрана: {e}", speak=False)
        self.queue.put(("ai_result", result))
    threading.Thread(target=worker, daemon=True).start()

# _jf_run_command_fixed() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_run_command_fixed(self) -> None:
    text = self.command_var.get().strip()
    if not text:
        return
    self.sync_settings_from_ui()
    self.stats["commands"] = self.stats.get("commands", 0) + 1
    self.add_log(f"Користувач: {text}")
    norm = self.engine.normalize(text)

    if any(x in norm for x in ["що на екрані", "проаналізуй екран", "аналізуй екран", "подивись на екран"]):
        _jf_screen_async(self, text)
        return

    command, _, _ = self.engine.match_command(norm)
    direct_words = [
        "відкрий", "запусти", "знайди", "пошук", "клік", "клик",
        "миша", "мишку", "курсор", "вправо", "вліво", "вниз", "вгору",
        "скрол", "прокрути", "введи текст", "напиши в блокноті",
        "зроби скріншот", "увімкни", "вимкни", "disabled_panel", "disabled_panel"
    ]
    is_direct = any(x in norm for x in direct_words)
    if not is_direct and (command is None or command == "ai_help"):
        self.ask_ai_async(text)
        return
    try:
        result = self.engine.execute(text)
    except Exception as e:
        result = CommandResult(False, f"Помилка виконання команди: {e}", speak=False)
    self.handle_result(result)

# _jf_quick_fixed() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf_quick_fixed(self, text: str) -> None:
    try:
        self.command_var.set(text)
        self.run_command()
    except Exception as e:
        self.add_log("Помилка швидкої команди: " + str(e))

try:
    ModernJarvisApp.handle_result = _jf_handle_result_fixed
    ModernJarvisApp.run_command = _jf_run_command_fixed
    ModernJarvisApp.quick = _jf_quick_fixed
    ModernJarvisApp.open_mini_mode_45 = _jf_open_mini_window
except NameError:
    pass

# _jf4_screenshot_only() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf4_screenshot_only(self) -> CommandResult:
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
        target_dir = Path.home() / "Desktop" / "Jarvis"
        target_dir.mkdir(parents=True, exist_ok=True)
        filename = "screen_" + _dt.datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
        target = target_dir / filename
        img = pyautogui.screenshot()

        img.save(target)
        try:
            img.save(SCREENSHOT_PATH)
        except Exception:
            pass
        return CommandResult(True, f"Скріншот зроблено і збережено: {target}", speak=False)
    except Exception as e:
        return CommandResult(False, f"Не вдалося зробити скріншот. Встановіть pyautogui. Деталі: {e}", speak=False)

JarvisEngine.screen_analyze = _jf4_screenshot_only

_OLD_EXECUTE_INNER_JF4 = JarvisEngine._execute_inner
# _execute_inner_jf4() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_jf4(self, raw_text: str, text: str) -> CommandResult:
    t = _j45_norm(raw_text or text)

    if any(x in t for x in [
        "що на екрані", "що на экране", "проаналізуй екран", "аналізуй екран",
        "подивись на екран", "зроби скріншот", "зроби скриншот", "скріншот", "скриншот"
    ]):
        return self.screen_analyze()
    return _OLD_EXECUTE_INNER_JF4(self, raw_text, text)
JarvisEngine._execute_inner = _execute_inner_jf4

# _jf4_screen_async() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf4_screen_async(self, text: str):
    self.set_status("Роблю скріншот…")
    self.add_log("Джарвіс: роблю скріншот екрана...")
    # worker() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def worker():
        try:
            result = self.engine.execute(text)
        except Exception as e:
            result = CommandResult(False, f"Помилка скріншота: {e}", speak=False)
        self.queue.put(("ai_result", result))
    threading.Thread(target=worker, daemon=True).start()

# _jf4_run_command() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf4_run_command(self) -> None:
    text = self.command_var.get().strip()
    if not text:
        return
    self.sync_settings_from_ui()
    self.stats["commands"] = self.stats.get("commands", 0) + 1
    self.add_log(f"Користувач: {text}")
    norm = self.engine.normalize(text)
    if any(x in norm for x in ["що на екрані", "проаналізуй екран", "аналізуй екран", "подивись на екран"]):
        _jf4_screen_async(self, text)
        return
    command, _, _ = self.engine.match_command(norm)
    direct_words = [
        "відкрий", "запусти", "знайди", "пошук", "клік", "клик",
        "миша", "мишку", "курсор", "вправо", "вліво", "вниз", "вгору",
        "скрол", "прокрути", "введи текст", "напиши в блокноті",
        "зроби скріншот", "увімкни", "вимкни", "disabled_panel", "disabled_panel"
    ]
    is_direct = any(x in norm for x in direct_words)
    if not is_direct and (command is None or command == "ai_help"):
        self.ask_ai_async(text)
        return
    try:
        result = self.engine.execute(text)
    except Exception as e:
        result = CommandResult(False, f"Помилка виконання команди: {e}", speak=False)
    self.handle_result(result)

# _jf4_build_screen_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf4_build_screen_tab(self):
    card = self._card(
        self.tab_screen,
        "Скріншот екрана",
        "Тут залишено тільки безпечну функцію скріншота. Режим бачення/аналізу екрана повністю прибрано."
    )
    card.pack(fill="both", expand=True, padx=12, pady=12)

    buttons = ttk.Frame(card, style="Card.TFrame")
    buttons.pack(fill="x", padx=18, pady=14)
    ttk.Button(
        buttons,
        text="Зробити скріншот",
        style="Accent.TButton",
        command=lambda: self.quick("зроби скріншот")
    ).pack(side="left", padx=5)

    note = tk.Label(
        card,
        text="Скріншот зберігається у папку: Робочий стіл → Jarvis.",
        bg=CARD, fg=MUTED, font=("Segoe UI", 10), wraplength=900, justify="left"
    )
    note.pack(anchor="w", padx=18, pady=(10, 0))

# _jf4_add_scan_buttons() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jf4_add_scan_buttons(self):
    try:

        scan_card = self._card(self.tab_home, "Сканування комп'ютера", "Натисніть, щоб Джарвіс знайшов програми, ігри, ярлики та Steam-ігри на ПК. Після цього можна казати: 'відкрий назва'.")
        scan_card.grid(row=1, column=0, columnspan=2, sticky="ew", padx=0, pady=(0, 12))
        row = ttk.Frame(scan_card, style="Card.TFrame")
        row.pack(fill="x", padx=18, pady=12)
        ttk.Button(row, text="Сканувати весь ПК", style="Accent.TButton", command=self.scan_computer).pack(side="left", padx=5)
        ttk.Button(row, text="Показати знайдене", command=self.show_installed_apps).pack(side="left", padx=5)
    except Exception as e:
        try: self.add_log("Не вдалося додати кнопку сканування на головну: " + str(e))
        except Exception: pass
    try:

        settings_card = self._card(self.tab_settings, "Сканування програм і ігор", "Глибоке сканування шукає програми по дисках, меню Пуск, робочому столі та Steam-бібліотеках.")
        settings_card.pack(fill="x", padx=12, pady=(0, 12))
        row = ttk.Frame(settings_card, style="Card.TFrame")
        row.pack(fill="x", padx=18, pady=12)
        ttk.Button(row, text="Сканувати весь ПК", style="Accent.TButton", command=self.scan_computer).pack(side="left", padx=5)
        ttk.Button(row, text="Показати що знайдено", command=self.show_installed_apps).pack(side="left", padx=5)
    except Exception as e:
        try: self.add_log("Не вдалося додати кнопку сканування в налаштування: " + str(e))
        except Exception: pass

_OLD_BUILD_UI_JF4 = ModernJarvisApp._build_ui
# _build_ui_jf4() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_jf4(self):
    _OLD_BUILD_UI_JF4(self)
    _jf4_add_scan_buttons(self)
    try:
        self.add_log("Версія FINAL: у розділі екрана залишено тільки кнопку скріншота. Додано кнопку 'Сканувати весь ПК'.")
    except Exception:
        pass

try:
    ModernJarvisApp._build_ui = _build_ui_jf4
    ModernJarvisApp._build_screen_tab = _jf4_build_screen_tab
    ModernJarvisApp.run_command = _jf4_run_command
    ModernJarvisApp.quick = _jf_quick_fixed
except NameError:
    pass

# _final_clean_build_home_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_clean_build_home_tab(self):
    self.tab_home.columnconfigure(0, weight=2)
    self.tab_home.columnconfigure(1, weight=1)
    self.tab_home.rowconfigure(0, weight=1)

    hero = self._card(self.tab_home)
    hero.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=12)

    orb = tk.Canvas(hero, width=360, height=220, bg=CARD, highlightthickness=0)
    orb.pack(pady=(32, 8))
    self._draw_orb(orb, 180, 105)

    tk.Label(hero, text="ДЖАРВІС", bg=CARD, fg="#ffffff",
             font=("Segoe UI", 40, "bold")).pack()
    tk.Label(hero, text="Ваш віртуальний голосовий AI-помічник",
             bg=CARD, fg=ACCENT, font=("Segoe UI", 13)).pack(pady=(0, 18))

    hero_buttons = ttk.Frame(hero, style="Card.TFrame")
    hero_buttons.pack(pady=6)
    ttk.Button(hero_buttons, text="Чат",
               command=lambda: self.notebook.select(self.tab_chat)).pack(side="left", padx=6)
    ttk.Button(hero_buttons, text="Слухати",
               style="Accent.TButton", command=self.start_voice).pack(side="left", padx=6)

    quick = self._card(self.tab_home, "Швидкі дії",
                       "Натисни кнопку або скажи команду голосом.")
    quick.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=12)

    actions = [
        ("Відкрити YouTube", "відкрий YouTube"),
        ("Відкрити Google", "відкрий Google"),
        ("Напиши в блокноті", "напиши в блокноті: завтра захист диплома"),
        ("Калькулятор", "відкрий калькулятор"),
        ("Знайди в Google", "знайди в Google курс долара"),
        ("Знайди на YouTube", "знайди на YouTube музика для навчання"),
        ("Зробити скріншот", "зроби скріншот"),
        ("Сканувати весь ПК", "сканувати весь пк"),
        ("Аналітика", "покажи аналітику"),
    ]
    for title, cmd in actions:
        ttk.Button(quick, text=title, command=lambda c=cmd: self.quick(c)).pack(fill="x", padx=18, pady=5)

# _final_clean_build_screen_tab() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_clean_build_screen_tab(self):
    card = self._card(
        self.tab_screen,
        "Скріншот",
        "Тут залишено тільки просту функцію скріншота. Аналіз/бачення екрана прибрано повністю."
    )
    card.pack(fill="both", expand=True, padx=12, pady=12)

    row = ttk.Frame(card, style="Card.TFrame")
    row.pack(fill="x", padx=18, pady=18)
    ttk.Button(row, text="Зробити скріншот",
               style="Accent.TButton",
               command=lambda: self.quick("зроби скріншот")).pack(side="left", padx=5)

    note = tk.Label(
        card,
        text="Скріншот зберігається у папку: Робочий стіл → Jarvis.",
        bg=CARD, fg=MUTED, font=("Segoe UI", 10), wraplength=900, justify="left"
    )
    note.pack(anchor="w", padx=18, pady=(0, 12))

try:
    ModernJarvisApp._build_home_tab = _final_clean_build_home_tab
    ModernJarvisApp._build_screen_tab = _final_clean_build_screen_tab
except NameError:
    pass

# _final_pretty_analytics_text() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_pretty_analytics_text(self):
    try:
        total = int(self.stats.get("commands", 0)) if hasattr(self, "stats") else 0
        ok = int(self.stats.get("ok", 0)) if hasattr(self, "stats") else 0
        fail = int(self.stats.get("fail", 0)) if hasattr(self, "stats") else 0
    except Exception:
        total = ok = fail = 0
    try:
        hist_count = 0
        last_items = []
        if HISTORY_PATH.exists():
            lines = HISTORY_PATH.read_text(encoding="utf-8", errors="ignore").splitlines()
            hist_count = len([x for x in lines if x.strip()])
            for line in lines[-8:]:
                try:
                    obj = json.loads(line)
                    cmd = obj.get("command") or obj.get("text") or ""
                    res = obj.get("result") or obj.get("message") or ""
                    if cmd or res:
                        last_items.append(f"  • {str(cmd)[:55]}  →  {str(res)[:70]}")
                except Exception:
                    if line.strip():
                        last_items.append("  • " + line[:110])
        last_text = "\n".join(last_items) if last_items else "  • Поки немає збережених команд."
    except Exception:
        hist_count = 0
        last_text = "  • Історію не вдалося прочитати."
    cfg = getattr(self.engine, "config", {}) if hasattr(self, "engine") else {}
    return (
        "АНАЛІТИКА ДЖАРВІСА\n"
        "────────────────────────────────────────\n\n"
        f"Команди у цій сесії: {total}\n"
        f"Успішно виконано: {ok}\n"
        f"Не розпізнано / помилки: {fail}\n"
        f"Записів у файлі історії: {hist_count}\n\n"
        "Поточні налаштування:\n"
        f"  • Голос: {cfg.get('edge_tts_voice', 'uk-UA-OstapNeural')}\n"
        f"  • Мова розпізнавання: {cfg.get('speech_language', 'uk-UA')}\n"
        f"  • Ollama модель: {cfg.get('ollama_model', 'gemma3:1b')}\n"
        f"  • Службова функція: {'увімкнено' if cfg.get('safe_mode', True) else 'вимкнено'}\n"
        f"  • Службова функція: {'увімкнено' if cfg.get('confirm_actions', True) else 'вимкнено'}\n\n"
        "Останні дії:\n"
        f"{last_text}\n"
    )

# _final_refresh_analytics_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_refresh_analytics_clean(self):
    if not hasattr(self, "analytics_text"):
        return
    try:
        self.analytics_text.config(state="normal")
        self.analytics_text.delete("1.0", "end")
        self.analytics_text.insert("end", _final_pretty_analytics_text(self))
        self.analytics_text.config(state="disabled")
    except Exception:
        try:
            self.analytics_text.delete("1.0", "end")
            self.analytics_text.insert("end", _final_pretty_analytics_text(self))
        except Exception:
            pass

# _final_build_analytics_tab_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_build_analytics_tab_clean(self):
    card = self._card(self.tab_analytics, "Аналітика", "Статистика команд, останні дії та експорт історії для дипломного тестування.")
    card.pack(fill="both", expand=True, padx=12, pady=12)
    top = ttk.Frame(card, style="Card.TFrame")
    top.pack(fill="x", padx=18, pady=(10, 4))
    ttk.Button(top, text="Оновити", style="Accent.TButton", command=self.refresh_analytics).pack(side="left", padx=5)
    ttk.Button(top, text="Експортувати історію", command=self.export_history).pack(side="left", padx=5)
    ttk.Button(top, text="Очистити журнал у вікні", command=lambda: self.log_box.delete("1.0", "end") if hasattr(self, "log_box") else None).pack(side="left", padx=5)
    self.analytics_text = tk.Text(card, bg="#050816", fg="#dbeafe", insertbackground="white", relief="flat", font=("Consolas", 12), height=18, wrap="word")
    self.analytics_text.pack(fill="both", expand=True, padx=18, pady=(8, 18))
    self.refresh_analytics()

# _final_handle_result_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_handle_result_clean(self, result):
    msg = str(getattr(result, "message", ""))

    if "Аналітика Джарвіса" in msg or msg.startswith("АНАЛІТИКА ДЖАРВІСА"):
        try:
            self.notebook.select(self.tab_analytics)
        except Exception:
            pass
        try:
            self.refresh_analytics()
        except Exception:
            pass
        try:
            self.set_status("Аналітика оновлена. Відкрито вкладку Аналітика.")
        except Exception:
            pass
        try:
            self.add_log("Джарвіс: Аналітика оновлена у вкладці Аналітика.")
        except Exception:
            pass
        return
    try:
        if getattr(result, "ok", False): self.stats["ok"] += 1
        else: self.stats["fail"] += 1
    except Exception:
        pass

    short_msg = msg.replace("\n", " ").strip()
    if len(short_msg) > 160:
        short_msg = short_msg[:157] + "..."
    try:
        self.set_status(short_msg)
    except Exception:
        pass
    if getattr(result, "speak", False):
        threading.Thread(target=lambda: self.engine.speak(msg), daemon=True).start()
    else:
        try: self.add_log("Джарвіс: " + msg)
        except Exception: pass
    try:
        self.refresh_analytics()
    except Exception:
        pass

# _final_quick_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_quick_clean(self, text: str):

    if str(text).strip().lower() in ["покажи аналітику", "аналітика"]:
        try:
            self.notebook.select(self.tab_analytics)
            self.refresh_analytics()
            self.set_status("Відкрито аналітику.")
            return
        except Exception:
            pass
    try:
        self.command_var.set(text)
    except Exception:
        pass
    self.run_command()

try:
    ModernJarvisApp._build_analytics_tab = _final_build_analytics_tab_clean
    ModernJarvisApp.refresh_analytics = _final_refresh_analytics_clean
    ModernJarvisApp.handle_result = _final_handle_result_clean
    ModernJarvisApp.quick = _final_quick_clean
except NameError:
    pass

SELF_ECHO_PATTERNS = [
    "так відкриваю", "так так відкриваю", "так шукаю", "так так шукаю",
    "так записую", "так виконую", "відкриваю youtube", "відкриваю ютуб",
    "шукаю в google", "шукаю на youtube", "готово відкрито",
]

SELF_ECHO_PREFIXES = [
    "так, відкриваю", "так відкриваю", "так, шукаю", "так шукаю",
    "добре відкриваю", "зараз відкриваю", "джарвіс так",
]

# _jarvis_clean_text_for_echo() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_clean_text_for_echo(text: str) -> str:
    """Спрощує текст для перевірки, чи це не відповідь самого асистента."""
    try:
        t = str(text).lower().replace("ё", "е").strip()
        t = t.replace(",", " ").replace(".", " ").replace("!", " ").replace("?", " ")
        t = re.sub(r"\s+", " ", t).strip()
        return t
    except Exception:
        return str(text).lower().strip()

# _jarvis_is_self_echo() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_is_self_echo(text: str) -> bool:
    """Повертає True, якщо фраза схожа на те, що Джарвіс сам щойно сказав.

    Це потрібно, бо інколи мікрофон чує озвучку асистента і знову
    виконує її як команду. Наприклад: Джарвіс сказав "Так, відкриваю YouTube",
    мікрофон почув "так так відкриваю", і програма не повинна робити пошук.
    """
    t = _jarvis_clean_text_for_echo(text)
    if not t:
        return False
    if t in SELF_ECHO_PATTERNS:
        return True
    if any(t.startswith(p) for p in SELF_ECHO_PREFIXES):
        return True

    words = t.split()
    if len(words) <= 5 and words and words[0] in ["так", "добре", "ок", "okay"]:
        if any(w in t for w in ["відкриваю", "шукаю", "записую", "виконую"]):
            return True
    return False

_OLD_PROCESS_VOICE_TEXT_NO_ECHO = JarvisEngine.process_voice_text

# _process_voice_text_no_echo() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _process_voice_text_no_echo(self, raw_text: str):
    """Голосова команда з фільтром від самопрослуховування."""
    if _jarvis_is_self_echo(raw_text):
        try:
            self.log("Ігнорую фразу, схожу на озвучку самого Джарвіса: " + str(raw_text))
        except Exception:
            pass
        return None
    return _OLD_PROCESS_VOICE_TEXT_NO_ECHO(self, raw_text)

JarvisEngine.process_voice_text = _process_voice_text_no_echo

_OLD_RUN_COMMAND_MANUAL_ONLY = ModernJarvisApp.run_command

# _run_command_manual_only() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _run_command_manual_only(self):
    """Виконує тільки те, що користувач сам написав у нижньому полі.

    Після натискання Enter або кнопки "Виконати" поле очищається,
    щоб воно не виглядало як автоматичний чат. Голосові команди сюди не вставляються.
    """
    text = ""
    try:
        text = self.command_var.get().strip()
    except Exception:
        pass
    if not text:
        try:
            self.set_status("Введіть команду вручну або натисніть 'Слухати'.")
        except Exception:
            pass
        return
    if _jarvis_is_self_echo(text):
        try:
            self.command_var.set("")
            self.set_status("Фразу схожу на відповідь Джарвіса проігноровано.")
            self.add_log("Система: проігноровано самоповтор у ручному полі: " + text)
        except Exception:
            pass
        return
    try:
        self.command_var.set("")
    except Exception:
        pass

    try:
        self.stats["commands"] += 1
    except Exception:
        pass
    try:
        result = self.engine.execute(text)
    except Exception as e:
        result = CommandResult(False, f"Помилка виконання команди: {e}", speak=False)
    self.handle_result(result)

ModernJarvisApp.run_command = _run_command_manual_only

# _quick_no_entry_fill() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _quick_no_entry_fill(self, text: str):
    """Виконання швидких кнопок без заповнення поля вводу."""
    clean = str(text).strip()
    if not clean:
        return
    if clean.lower() in ["покажи аналітику", "аналітика"]:
        try:
            self.notebook.select(self.tab_analytics)
            self.refresh_analytics()
            self.set_status("Відкрито аналітику.")
        except Exception:
            pass
        return
    if _jarvis_is_self_echo(clean):
        try:
            self.set_status("Самоповтор проігноровано.")
        except Exception:
            pass
        return
    try:
        self.stats["commands"] += 1
    except Exception:
        pass
    try:
        result = self.engine.execute(clean)
    except Exception as e:
        result = CommandResult(False, f"Помилка швидкої команди: {e}", speak=False)
    self.handle_result(result)

ModernJarvisApp.quick = _quick_no_entry_fill

# _process_queue_no_entry_fill() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _process_queue_no_entry_fill(self) -> None:
    """Обробляє події з голосового потоку.

    Важливо: раніше тут був рядок self.command_var.set(payload), через який
    розпізнана фраза автоматично з'являлась у нижньому полі. Тепер цього немає.
    Нижнє поле використовується тільки для ручного введення користувача.
    """
    try:
        while not self.queue.empty():
            kind, payload = self.queue.get_nowait()
            if kind == "command":

                if _jarvis_is_self_echo(payload):
                    self.add_log(f"Голос проігноровано як самоповтор: {payload}")
                    self.set_status("Проігноровано фразу, схожу на відповідь Джарвіса.")
                    continue
                self.add_log(f"Голос: {payload}")
                self.set_status("Почув команду. Виконую автоматично…")
                try:
                    self.stats["voice"] += 1
                    self.stats["commands"] += 1
                except Exception:
                    pass
                # voice_job() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
                def voice_job(text=payload):
                    try:
                        result = self.engine.process_voice_text(text)
                    except Exception as e:
                        result = CommandResult(False, f"Помилка обробки голосової команди: {e}", speak=False)
                    self.queue.put(("voice_result", result))
                threading.Thread(target=voice_job, daemon=True).start()
            elif kind == "voice_result":
                if payload is not None:
                    self.handle_result(payload)
            elif kind == "ai_result":
                try:
                    self.ai_busy = False
                except Exception:
                    pass
                self.handle_result(payload)
            elif kind == "error":
                self.add_log("Помилка: " + str(payload))
                self.set_status(str(payload))
                try:
                    messagebox.showwarning("Голосовий режим", str(payload))
                except Exception:
                    pass
            elif kind == "log_status":
                self.add_log(str(payload))
                self.set_status(str(payload))
            elif kind == "log":
                self.add_log(str(payload))
            else:
                self.add_log(str(payload))
    except Exception as e:
        try:
            self.add_log("Помилка обробки черги: " + str(e))
        except Exception:
            pass
    self.after(200, self.process_queue)

ModernJarvisApp.process_queue = _process_queue_no_entry_fill

# _make_manual_input_hint() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _make_manual_input_hint(self):
    try:
        self.command_entry.delete(0, "end")
        self.command_entry.insert(0, "")
        self.command_entry.configure(fg="white")
    except Exception:
        pass

_OLD_BUILD_UI_MANUAL_HINT = ModernJarvisApp._build_ui

# _build_ui_manual_hint() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_manual_hint(self):
    _OLD_BUILD_UI_MANUAL_HINT(self)
    try:
        self.set_status("Готово. Нижнє поле — тільки для ручного введення; голос туди не вставляється.")
    except Exception:
        pass
    try:
        self.add_log("Оновлення: нижнє поле вводу тепер ручне. Голосові фрази не вставляються в нього автоматично.")
        self.add_log("Оновлення: додано фільтр самоповторів типу 'так так відкриваю'.")
    except Exception:
        pass

ModernJarvisApp._build_ui = _build_ui_manual_hint

# _jarvis_clean_assistant_message() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_clean_assistant_message(message: str) -> str:
    """Убирает двойные подтверждения типа 'Так, так, відкриваю Google'.

    Причина проблемы: иногда Smart Understanding или голосовой фильтр возвращают
    фразу с двумя подтверждениями подряд. Для пользователя это выглядит странно,
    поэтому перед журналом и озвучкой текст очищается.
    """
    try:
        msg = str(message).strip()
        if not msg:
            return msg

        msg = re.sub(r"(?i)^\s*так\s*[,!\.\-]*\s*так\s*[,!\.\-]*\s*", "Так, ", msg)
        msg = re.sub(r"(?i)^\s*добре\s*[,!\.\-]*\s*добре\s*[,!\.\-]*\s*", "Добре, ", msg)
        msg = re.sub(r"(?i)^\s*ок\s*[,!\.\-]*\s*ок\s*[,!\.\-]*\s*", "Ок, ", msg)

        msg = re.sub(r"\s+,", ",", msg)
        msg = re.sub(r",\s*,", ",", msg)
        msg = re.sub(r"\s+", " ", msg).strip()
        return msg
    except Exception:
        return str(message)

_OLD_JARVIS_IS_SELF_ECHO_PATCH3 = _jarvis_is_self_echo

# _jarvis_is_self_echo_patch3() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_is_self_echo_patch3(text: str) -> bool:
    t = _jarvis_clean_text_for_echo(text)
    if _OLD_JARVIS_IS_SELF_ECHO_PATCH3(text):
        return True
    if not t:
        return False

    action_words = ["відкриваю", "відкриває", "шукаю", "записую", "виконую", "відкрито"]
    if any(t.startswith(p) for p in ["так ", "добре ", "ок ", "okay "]):
        if any(w in t for w in action_words):
            return True

    if t.startswith("так так ") and any(w in t for w in action_words + ["google", "youtube", "ютуб"]):
        return True
    return False

_jarvis_is_self_echo = _jarvis_is_self_echo_patch3

_OLD_ENGINE_SPEAK_PATCH3 = JarvisEngine.speak

# _engine_speak_clean_patch3() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _engine_speak_clean_patch3(self, text: str, force: bool = False) -> None:
    return _OLD_ENGINE_SPEAK_PATCH3(self, _jarvis_clean_assistant_message(text), force=force)

JarvisEngine.speak = _engine_speak_clean_patch3

_OLD_HANDLE_RESULT_PATCH3 = ModernJarvisApp.handle_result

# _handle_result_clean_patch3() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _handle_result_clean_patch3(self, result: CommandResult):
    try:
        result.message = _jarvis_clean_assistant_message(result.message)
    except Exception:
        pass
    return _OLD_HANDLE_RESULT_PATCH3(self, result)

ModernJarvisApp.handle_result = _handle_result_clean_patch3

# _build_understanding_tab_with_voice_sliders() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_understanding_tab_with_voice_sliders(self):
    """Строит вкладку 'Розуміння' с настройками понимания и пауз речи."""
    card = self._card(
        self.tab_understand,
        "Розуміння команд",
        "Тут налаштовується, наскільки терпляче Джарвіс слухає і як точно розпізнає фрази."
    )
    card.pack(fill="both", expand=True, padx=12, pady=12)

    self.smart_mode_var = tk.BooleanVar(value=bool(self.engine.config.get("smart_understanding", True)))
    self.ollama_intent_var = tk.BooleanVar(value=bool(self.engine.config.get("ollama_intent_enabled", True)))
    self.autolearn_var = tk.BooleanVar(value=bool(self.engine.config.get("auto_learning_enabled", True)))
    self.clarify_var = tk.BooleanVar(value=bool(self.engine.config.get("clarify_when_unsure", True)))

    switches = ttk.Frame(card, style="Card.TFrame")
    switches.pack(fill="x", padx=18, pady=(12, 4))
    for text, var in [
        ("Увімкнути Smart Understanding", self.smart_mode_var),
        ("Використовувати Ollama для складних фраз", self.ollama_intent_var),
        ("Самонавчання команд", self.autolearn_var),
        ("Якщо не зрозумів — уточнювати", self.clarify_var),
    ]:
        ttk.Checkbutton(switches, text=text, variable=var, command=self.save_understanding_settings).pack(anchor="w", pady=5)

    self.confidence_var = tk.DoubleVar(value=float(self.engine.config.get("confidence_threshold", 0.58)))
    self._slider(card, "Чутливість розпізнавання команд", self.confidence_var, 0.35, 0.90)

    tk.Label(
        card,
        text="Налаштування спокійної розмови",
        bg=CARD,
        fg=ACCENT,
        font=("Segoe UI", 12, "bold")
    ).pack(anchor="w", padx=18, pady=(16, 4))

    tk.Label(
        card,
        text="Якщо Джарвіс перебиває або виконує команду, поки ви ще говорите — збільшіть паузу після мовлення.",
        bg=CARD,
        fg=MUTED,
        wraplength=850,
        justify="left",
        font=("Segoe UI", 9)
    ).pack(anchor="w", padx=18, pady=(0, 8))

    self.voice_timeout_var_final = tk.IntVar(value=int(self.engine.config.get("voice_timeout_seconds", 7)))
    self.phrase_limit_var_final = tk.IntVar(value=int(self.engine.config.get("phrase_time_limit_seconds", 14)))
    self.pause_after_speech_var_final = tk.DoubleVar(value=float(self.engine.config.get("pause_threshold", self.engine.config.get("voice_pause_threshold", 1.55))))

    self._slider(card, "Чекати початок мовлення, сек", self.voice_timeout_var_final, 3, 15)
    self._slider(card, "Максимальна довжина однієї команди, сек", self.phrase_limit_var_final, 6, 30)
    self._slider(card, "Пауза після мовлення, сек — більше = Джарвіс довше чекає", self.pause_after_speech_var_final, 0.6, 3.5)

    buttons = ttk.Frame(card, style="Card.TFrame")
    buttons.pack(fill="x", padx=18, pady=16)
    ttk.Button(buttons, text="Зберегти налаштування", style="Accent.TButton", command=self.save_understanding_settings).pack(side="left", padx=5)
    ttk.Button(buttons, text="Повільніше слухати", command=lambda: _set_calm_listening_preset(self)).pack(side="left", padx=5)
    ttk.Button(buttons, text="Звичайний режим", command=lambda: _set_normal_listening_preset(self)).pack(side="left", padx=5)

ModernJarvisApp._build_understanding_tab = _build_understanding_tab_with_voice_sliders

# _set_calm_listening_preset() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _set_calm_listening_preset(app):
    """Профиль для спокойной речи: Джарвис дольше ждёт окончание фразы."""
    try:
        app.voice_timeout_var_final.set(9)
        app.phrase_limit_var_final.set(20)
        app.pause_after_speech_var_final.set(2.2)
        app.save_understanding_settings()
        app.set_status("Увімкнено спокійне слухання: Джарвіс довше чекає, поки ви договорите.")
    except Exception as e:
        app.add_log("Помилка налаштування спокійного режиму: " + str(e))

# _set_normal_listening_preset() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _set_normal_listening_preset(app):
    """Обычный профиль слушания."""
    try:
        app.voice_timeout_var_final.set(7)
        app.phrase_limit_var_final.set(14)
        app.pause_after_speech_var_final.set(1.55)
        app.save_understanding_settings()
        app.set_status("Увімкнено звичайний режим слухання.")
    except Exception as e:
        app.add_log("Помилка налаштування звичайного режиму: " + str(e))

_OLD_SAVE_UNDERSTANDING_PATCH3 = ModernJarvisApp.save_understanding_settings

# _save_understanding_settings_patch3() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _save_understanding_settings_patch3(self):
    """Сохраняет понимание команд + настройки пауз речи."""
    try:

        if hasattr(self, "smart_mode_var"):
            self.engine.config["smart_understanding"] = bool(self.smart_mode_var.get())
        if hasattr(self, "ollama_intent_var"):
            self.engine.config["ollama_intent_enabled"] = bool(self.ollama_intent_var.get())
        if hasattr(self, "autolearn_var"):
            self.engine.config["auto_learning_enabled"] = bool(self.autolearn_var.get())
        if hasattr(self, "clarify_var"):
            self.engine.config["clarify_when_unsure"] = bool(self.clarify_var.get())
        if hasattr(self, "confidence_var"):
            self.engine.config["confidence_threshold"] = float(self.confidence_var.get())

        if hasattr(self, "voice_timeout_var_final"):
            self.engine.config["voice_timeout_seconds"] = int(float(self.voice_timeout_var_final.get()))
        if hasattr(self, "phrase_limit_var_final"):
            val = int(float(self.phrase_limit_var_final.get()))
            self.engine.config["phrase_time_limit_seconds"] = val
            self.engine.config["voice_phrase_time_limit_seconds"] = val
        if hasattr(self, "pause_after_speech_var_final"):
            pause = round(float(self.pause_after_speech_var_final.get()), 2)
            self.engine.config["pause_threshold"] = pause
            self.engine.config["voice_pause_threshold"] = pause

        self.engine.save_config()
        self.add_log(
            "Налаштування збережено. Якщо голосовий режим уже був увімкнений, "
            "натисніть Стоп і знову Слухати, щоб нова пауза точно застосувалась."
        )
    except Exception as e:
        self.add_log("Помилка збереження налаштувань розуміння: " + str(e))

ModernJarvisApp.save_understanding_settings = _save_understanding_settings_patch3

# _apply_calm_defaults_patch3() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _apply_calm_defaults_patch3(app):
    try:
        cfg = app.engine.config
        cfg.setdefault("voice_timeout_seconds", 7)
        cfg.setdefault("phrase_time_limit_seconds", 16)
        cfg.setdefault("voice_phrase_time_limit_seconds", cfg.get("phrase_time_limit_seconds", 16))
        cfg.setdefault("pause_threshold", 1.8)
        cfg.setdefault("voice_pause_threshold", cfg.get("pause_threshold", 1.8))
        app.engine.save_config()
    except Exception:
        pass

_OLD_BUILD_UI_PATCH3 = ModernJarvisApp._build_ui

# _build_ui_patch3() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_patch3(self):
    _apply_calm_defaults_patch3(self)
    _OLD_BUILD_UI_PATCH3(self)
    try:
        self.add_log("Оновлення: прибрано подвійне 'Так, так'.")
        self.add_log("Оновлення: у вкладці 'Розуміння' додані ползунки паузи, щоб Джарвіс не поспішав.")
    except Exception:
        pass

ModernJarvisApp._build_ui = _build_ui_patch3

_OLD_EXECUTE_INNER_CONFIRM_ONLY_FINAL = JarvisEngine._execute_inner

# _confirm_final_norm() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _confirm_final_norm(text: str) -> str:
    """Нормалізуємо фразу для перевірки підтвердження/закриття."""
    t = str(text or '').lower().strip()
    repl = {
        'google': 'гугл',
        'youtube': 'ютуб',
        'chrome': 'хром',
        'opera gx': 'опера gx',
        'opera': 'опера',
        'browser': 'браузер',
        'close': 'закрий',
        'закрой': 'закрий',
        'выключи': 'вимкни',
        'компьютер': 'компютер',
        'пк': 'компютер',
    }
    for a, b in repl.items():
        t = t.replace(a, b)
    t = re.sub(r"[^а-яіїєґa-z0-9\s]", " ", t, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", t).strip()

# _confirm_final_get_close_targets() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _confirm_final_get_close_targets(t: str):
    """Повертає список процесів Windows, які можна закрити після підтвердження."""
    targets = []

    if any(x in t for x in ['гугл', 'ютуб', 'браузер', 'хром', 'опера', 'edge', 'firefox', 'brave']):
        if any(x in t for x in ['опера', 'opera']):
            targets += ['opera.exe']
        elif any(x in t for x in ['edge']):
            targets += ['msedge.exe']
        elif any(x in t for x in ['firefox']):
            targets += ['firefox.exe']
        elif any(x in t for x in ['brave']):
            targets += ['brave.exe']
        elif any(x in t for x in ['хром', 'chrome']):
            targets += ['chrome.exe']
        else:

            targets += ['opera.exe', 'chrome.exe', 'msedge.exe', 'firefox.exe', 'brave.exe']

    if 'discord' in t or 'дискорд' in t:
        targets += ['Discord.exe']
    if 'steam' in t or 'стім' in t or 'стим' in t:
        targets += ['steam.exe']
    if 'spotify' in t or 'спотіфай' in t or 'спотифай' in t:
        targets += ['Spotify.exe']
    if 'telegram' in t or 'телеграм' in t:
        targets += ['Telegram.exe']
    if 'блокнот' in t or 'notepad' in t:
        targets += ['notepad.exe']
    if 'калькулятор' in t or 'calculator' in t:
        targets += ['CalculatorApp.exe', 'calc.exe']

    out = []
    for x in targets:
        if x not in out:
            out.append(x)
    return out

# _confirm_final_is_close_command() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _confirm_final_is_close_command(t: str) -> bool:
    """Чи просить користувач закрити програму/браузер."""
    close_words = ['закрий', 'закрити', 'зачини', 'закрой', 'close']
    return any(w in t for w in close_words)

# _confirm_final_is_shutdown_command() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _confirm_final_is_shutdown_command(t: str) -> bool:
    """Чи просить користувач вимкнути ПК."""
    return any(x in t for x in [
        'вимкни комп', 'вимкни компютер', 'вимкни пк',
        'выключи комп', 'выключи компьютер', 'shutdown',
        'заверши роботу комп', 'завершити роботу комп'
    ])

# _confirm_final_execute_close() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _confirm_final_execute_close(targets):
    """Закриває процеси через taskkill. Це виконується тільки після підтвердження."""
    if not targets:
        return CommandResult(False, 'Не зрозумів, яку програму потрібно закрити.')
    closed = []
    errors = []
    for exe in targets:
        try:
            subprocess.run(['taskkill', '/IM', exe, '/F'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
            closed.append(exe)
        except Exception as e:
            errors.append(f'{exe}: {e}')
    if closed:
        return CommandResult(True, 'Підтверджено. Закриваю: ' + ', '.join(closed) + '.')
    return CommandResult(False, 'Не вдалося закрити програму. ' + '; '.join(errors))

# _execute_inner_confirm_only_final() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_confirm_only_final(self, raw_text: str, text: str) -> CommandResult:
    """Фінальний шар команд: підтвердження тільки для закриття/вимкнення."""
    t = _confirm_final_norm(raw_text or text)

    pending = getattr(self, '_final_pending_confirmation', None)
    if pending:
        if any(x in t for x in ['так', 'да', 'yes', 'підтверджую', 'підтверджую', 'виконай', 'можна']):
            self._final_pending_confirmation = None
            if pending.get('action') == 'shutdown':
                try:
                    subprocess.Popen(['shutdown', '/s', '/t', '10'])
                    return CommandResult(True, "Підтверджено. Комп'ютер буде вимкнено через 10 секунд.")
                except Exception as e:
                    return CommandResult(False, f"Не вдалося вимкнути комп'ютер: {e}")
            if pending.get('action') == 'close':
                return _confirm_final_execute_close(pending.get('targets', []))
            return CommandResult(True, 'Підтверджено.')

        if any(x in t for x in ['ні', 'нет', 'no', 'скасуй', 'відміна', 'отмена', 'cancel']):
            self._final_pending_confirmation = None
            return CommandResult(True, 'Добре, дію скасовано.')

        return CommandResult(True, "Потрібне підтвердження. Скажіть 'так' для виконання або 'скасуй' для відміни.")

    if _confirm_final_is_shutdown_command(t):
        self._final_pending_confirmation = {'action': 'shutdown', 'text': raw_text}
        return CommandResult(True, "Ви точно хочете вимкнути комп'ютер? Скажіть 'так' або 'скасуй'.")

    if _confirm_final_is_close_command(t):
        targets = _confirm_final_get_close_targets(t)
        if targets:
            self._final_pending_confirmation = {'action': 'close', 'targets': targets, 'text': raw_text}
            return CommandResult(True, 'Ви точно хочете закрити: ' + ', '.join(targets) + "? Скажіть 'так' або 'скасуй'.")

    old_confirm_risky = self.config.get('confirm_risky_actions', True)
    old_confirm_actions = self.config.get('confirm_actions', True)
    try:
        self.config['confirm_risky_actions'] = False
        self.config['confirm_actions'] = False

        if hasattr(self, '_j45_pending_confirmation'):
            self._j45_pending_confirmation = None
        return _OLD_EXECUTE_INNER_CONFIRM_ONLY_FINAL(self, raw_text, text)
    finally:
        self.config['confirm_risky_actions'] = old_confirm_risky
        self.config['confirm_actions'] = old_confirm_actions

JarvisEngine._execute_inner = _execute_inner_confirm_only_final

_OLD_SHOW_ANALYTICS_TEXT_CONFIRM_FINAL = _analytics_text if '_analytics_text' in globals() else None

# _confirmation_status_text_for_ui() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _confirmation_status_text_for_ui(engine):
    return (
        'Закриття програм і браузера виконується окремими командами '
        'та вимкнення комп’ютера. Відкриття сайтів і програм виконується одразу.'
    )

_BASE_EXECUTE_WITHOUT_CONFIRM = globals().get('_OLD_EXECUTE_INNER_CONFIRM_ONLY_FINAL', JarvisEngine._execute_inner)

# _no_confirm_norm() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _no_confirm_norm(text: str) -> str:
    """Спрощує текст команди для перевірки закриття/вимкнення."""
    t = str(text or '').lower().strip()
    repl = {
        'google': 'гугл', 'youtube': 'ютуб', 'chrome': 'хром', 'opera gx': 'опера gx',
        'opera': 'опера', 'browser': 'браузер', 'close': 'закрий', 'закрой': 'закрий',
        'выключи': 'вимкни', 'компьютер': 'компютер', 'пк': 'компютер',
    }
    for a, b in repl.items():
        t = t.replace(a, b)
    t = re.sub(r"[^а-яіїєґa-z0-9\s]", " ", t, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", t).strip()

# _no_confirm_is_shutdown() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _no_confirm_is_shutdown(t: str) -> bool:
    """Перевіряє, чи користувач явно просить вимкнути комп'ютер."""
    return any(x in t for x in [
        'вимкни комп', 'вимкни компютер', 'вимкни пк',
        'выключи комп', 'выключи компьютер', 'shutdown',
        'заверши роботу комп', 'завершити роботу комп'
    ])

# _no_confirm_close_targets() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _no_confirm_close_targets(t: str):
    """Повертає процеси для закриття, якщо користувач явно сказав 'закрий ...'."""
    if not any(w in t for w in ['закрий', 'закрити', 'зачини', 'закрой', 'close']):
        return []
    targets = []
    if any(x in t for x in ['гугл', 'ютуб', 'браузер', 'хром', 'опера', 'edge', 'firefox', 'brave']):
        if 'опера' in t or 'opera' in t:
            targets.append('opera.exe')
        elif 'edge' in t:
            targets.append('msedge.exe')
        elif 'firefox' in t:
            targets.append('firefox.exe')
        elif 'brave' in t:
            targets.append('brave.exe')
        elif 'хром' in t or 'chrome' in t:
            targets.append('chrome.exe')
        else:
            targets += ['opera.exe', 'chrome.exe', 'msedge.exe', 'firefox.exe', 'brave.exe']
    if 'discord' in t or 'дискорд' in t:
        targets.append('Discord.exe')
    if 'steam' in t or 'стім' in t or 'стим' in t:
        targets.append('steam.exe')
    if 'spotify' in t or 'спотіфай' in t or 'спотифай' in t:
        targets.append('Spotify.exe')
    if 'telegram' in t or 'телеграм' in t:
        targets.append('Telegram.exe')
    if 'блокнот' in t or 'notepad' in t:
        targets.append('notepad.exe')
    if 'калькулятор' in t or 'calculator' in t:
        targets += ['CalculatorApp.exe', 'calc.exe']
    out = []
    for x in targets:
        if x not in out:
            out.append(x)
    return out

# _no_confirm_execute_close() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _no_confirm_execute_close(targets):
    """Закриває процеси без питання-підтвердження."""
    if not targets:
        return CommandResult(False, 'Не зрозумів, яку програму потрібно закрити.')
    closed = []
    for exe in targets:
        try:
            subprocess.run(['taskkill', '/IM', exe, '/F'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
            closed.append(exe)
        except Exception:
            pass
    if closed:
        return CommandResult(True, 'Закриваю: ' + ', '.join(closed) + '.')
    return CommandResult(False, 'Не вдалося закрити програму або вона вже не запущена.')

# _execute_inner_no_confirmation_final() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_no_confirmation_final(self, raw_text: str, text: str) -> CommandResult:
    """Фінальний обробник команд без підтверджень і без уточнювальних питань."""
    t = _no_confirm_norm(raw_text or text)

    for attr in ['_final_pending_confirmation', '_j45_pending_confirmation']:
        if hasattr(self, attr):
            try:
                setattr(self, attr, None)
            except Exception:
                pass

    self.config['confirm_risky_actions'] = False
    self.config['confirm_actions'] = False
    self.config['clarify_unknown_enabled'] = False
    self.config['clarify_when_unsure'] = False

    if _no_confirm_is_shutdown(t):
        try:
            subprocess.Popen(['shutdown', '/s', '/t', '10'])
            return CommandResult(True, "Комп'ютер буде вимкнено через 10 секунд.")
        except Exception as e:
            return CommandResult(False, f"Не вдалося вимкнути комп'ютер: {e}")

    close_targets = _no_confirm_close_targets(t)
    if close_targets:
        return _no_confirm_execute_close(close_targets)

    result = _BASE_EXECUTE_WITHOUT_CONFIRM(self, raw_text, text)

    msg = str(getattr(result, 'message', ''))
    if 'Ви хотіли відкрити програму' in msg or 'Підтвердіть' in msg or 'Потрібне підтвердження' in msg:
        return CommandResult(False, 'Команду не зрозумів. Скажіть коротше або скористайтесь кнопками швидких дій.', speak=False)
    return result

JarvisEngine._execute_inner = _execute_inner_no_confirmation_final

_OLD_BUILD_UI_PATCH5 = ModernJarvisApp._build_ui

# _build_ui_patch5_no_confirm() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_patch5_no_confirm(self):
    try:
        self.engine.config['confirm_risky_actions'] = False
        self.engine.config['confirm_actions'] = False
        self.engine.config['clarify_unknown_enabled'] = False
        self.engine.config['clarify_when_unsure'] = False
        self.engine.save_config()
    except Exception:
        pass
    _OLD_BUILD_UI_PATCH5(self)
    try:
        self.add_log("Оновлення: підтвердження і уточнювальні питання повністю вимкнено.")
    except Exception:
        pass

ModernJarvisApp._build_ui = _build_ui_patch5_no_confirm

# _j6_norm() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j6_norm(text: str) -> str:
    """Упрощает текст для сравнения: убирает пунктуацию, лишние пробелы и приводит слова к единому виду."""
    try:
        t = str(text or '').lower().replace('ё', 'е').strip()
        repl = {
            'google': 'гугл', 'youtube': 'ютуб', 'you tube': 'ютуб',
            'джервис': 'джарвіс', 'откриваю': 'відкриваю', 'открываю': 'відкриваю',
            'ищу': 'шукаю', 'поищу': 'шукаю', 'гугле': 'гугл', 'ютубе': 'ютуб',
        }
        for a, b in repl.items():
            t = t.replace(a, b)
        t = re.sub(r"[^а-яіїєґa-z0-9\s]", " ", t, flags=re.IGNORECASE)
        return re.sub(r"\s+", " ", t).strip()
    except Exception:
        return str(text or '').lower().strip()

# _j6_is_echo_phrase() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j6_is_echo_phrase(text: str) -> bool:
    """Распознаёт фразы, которые почти точно являются голосом самого Джарвиса."""
    t = _j6_norm(text)
    if not t:
        return False

    direct_starts = [
        'так відкриваю', 'так так відкриваю', 'так шукаю', 'так так шукаю',
        'добре відкриваю', 'добре шукаю', 'ок відкриваю', 'ок шукаю',
        'зараз відкриваю', 'зараз шукаю', 'джарвіс так',
        'команду не зрозумів', 'мовлення не розпізнано',
    ]
    if any(t.startswith(p) for p in direct_starts):
        return True

    words = t.split()
    action_words = [
        'відкриваю', 'шукаю', 'записую', 'виконую', 'відкрито',
        'гугл', 'ютуб', 'opera', 'браузер', 'google', 'youtube'
    ]
    if len(words) <= 8 and words and words[0] in ['так', 'добре', 'ок', 'okay']:
        if any(w in t for w in action_words):
            return True

    if ('шукаю' in t or 'відкриваю' in t) and any(x in t for x in ['гугл', 'ютуб', 'google', 'youtube']):
        if words and words[0] in ['так', 'тактак', 'добре', 'ок']:
            return True

    return False

# _j6_estimate_speech_seconds() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j6_estimate_speech_seconds(text: str) -> float:
    """Примерно оценивает, сколько секунд будет длиться озвучка ответа."""
    words = len(str(text or '').split())
    return max(2.0, min(14.0, words * 0.55 + 1.2))

_OLD_SPEAK_PATCH6 = JarvisEngine.speak

# _speak_patch6_with_microphone_guard() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _speak_patch6_with_microphone_guard(self, text: str, force: bool = False) -> None:
    clean = _jarvis_clean_assistant_message(text) if '_jarvis_clean_assistant_message' in globals() else str(text)
    try:

        extra = float(self.config.get('ignore_after_speech_seconds', 2.8))
        self._jarvis_suppress_voice_until = time.time() + _j6_estimate_speech_seconds(clean) + max(0.0, extra)
        self._jarvis_last_spoken_text = clean
    except Exception:
        pass
    return _OLD_SPEAK_PATCH6(self, clean, force=force)

JarvisEngine.speak = _speak_patch6_with_microphone_guard

_OLD_PROCESS_VOICE_PATCH6 = JarvisEngine.process_voice_text

# _process_voice_text_patch6() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _process_voice_text_patch6(self, raw_text: str):
    try:

        until = float(getattr(self, '_jarvis_suppress_voice_until', 0.0) or 0.0)
        if time.time() < until:
            try:
                self.log('Голос проігноровано під час озвучки Джарвіса: ' + str(raw_text))
            except Exception:
                pass
            return None

        if _j6_is_echo_phrase(raw_text):
            try:
                self.log('Голос проігноровано як самоповтор: ' + str(raw_text))
            except Exception:
                pass
            return None
    except Exception:
        pass
    return _OLD_PROCESS_VOICE_PATCH6(self, raw_text)

JarvisEngine.process_voice_text = _process_voice_text_patch6

# _google_worker_run_patch6_noise() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _google_worker_run_patch6_noise(self):
    """Голосовой режим с шумоподавлением и настройками паузы.

    Главные настройки:
    - pause_threshold: сколько секунд тишины считать концом фразы;
    - phrase_time_limit: максимум одной команды;
    - ambient_noise_duration: сколько секунд калибровать шум комнаты;
    - energy_threshold: чувствительность микрофона.
    """
    try:
        # import speech_recognition as sr — підключає модуль speech_recognition для роботи програми.
        import speech_recognition as sr
    except Exception as e:
        self.output_queue.put(('error', f'Не встановлено SpeechRecognition/PyAudio: {e}'))
        return

    self.running = True
    recognizer = sr.Recognizer()
    cfg = self.engine.config

    try:
        recognizer.dynamic_energy_threshold = bool(cfg.get('dynamic_energy_threshold', True))
        recognizer.energy_threshold = int(float(cfg.get('energy_threshold', 500)))
        recognizer.pause_threshold = float(cfg.get('pause_threshold', cfg.get('voice_pause_threshold', 1.8)))
        recognizer.non_speaking_duration = float(cfg.get('non_speaking_duration', 0.65))
        recognizer.phrase_threshold = float(cfg.get('phrase_threshold', 0.35))
    except Exception:
        recognizer.dynamic_energy_threshold = True
        recognizer.energy_threshold = 500
        recognizer.pause_threshold = 1.8
        recognizer.non_speaking_duration = 0.65

    language = cfg.get('speech_language', 'uk-UA')
    timeout = int(cfg.get('voice_timeout_seconds', 7))
    phrase_limit = int(cfg.get('voice_phrase_time_limit_seconds', cfg.get('phrase_time_limit_seconds', 16)))
    ambient_duration = float(cfg.get('ambient_noise_duration', 1.2))

    try:
        with sr.Microphone() as source:
            self.output_queue.put(('log', 'Калібрування мікрофона і шуму кімнати…'))
            try:
                recognizer.adjust_for_ambient_noise(source, duration=ambient_duration)

                boost = float(cfg.get('energy_boost', 1.25))
                recognizer.energy_threshold = max(int(float(cfg.get('energy_threshold', 500))), int(recognizer.energy_threshold * boost))
            except Exception:
                pass

            self.output_queue.put(('log', f'Авто-голос запущено. Пауза: {recognizer.pause_threshold} c, максимум: {phrase_limit} c, поріг шуму: {int(recognizer.energy_threshold)}.'))

            while self.running:
                try:

                    until = float(getattr(self.engine, '_jarvis_suppress_voice_until', 0.0) or 0.0)
                    if time.time() < until:
                        time.sleep(0.15)
                        continue

                    audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
                    text = recognizer.recognize_google(audio, language=language).strip()
                    if text:
                        if _j6_is_echo_phrase(text):
                            self.output_queue.put(('log', 'Голос проігноровано як самоповтор: ' + text))
                            continue
                        self.output_queue.put(('command', text))
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:

                    self.output_queue.put(('log', 'Мовлення не розпізнано. Говоріть ближче до мікрофона або підніміть поріг шуму.'))
                except sr.RequestError as e:
                    self.output_queue.put(('error', f'Google Speech Recognition недоступний. Перевірте інтернет. Деталі: {e}'))
                    break
    except Exception as e:
        self.output_queue.put(('error', f'Помилка голосового режиму: {e}'))
    finally:
        self.running = False
        self.output_queue.put(('log', 'Голосовий режим зупинено.'))

GoogleSpeechWorker.run = _google_worker_run_patch6_noise

# _build_understanding_tab_patch6_noise() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_understanding_tab_patch6_noise(self):
    card = self._card(
        self.tab_understand,
        'Розуміння команд і мікрофон',
        'Тут можна налаштувати паузу, шумоподавлення і чутливість мікрофона, щоб Джарвіс не поспішав і не чув сам себе.'
    )
    card.pack(fill='both', expand=True, padx=12, pady=12)

    self.smart_mode_var = tk.BooleanVar(value=bool(self.engine.config.get('smart_understanding', True)))
    self.ollama_intent_var = tk.BooleanVar(value=bool(self.engine.config.get('ollama_intent_enabled', True)))
    self.autolearn_var = tk.BooleanVar(value=bool(self.engine.config.get('auto_learning_enabled', True)))
    self.dynamic_energy_var = tk.BooleanVar(value=bool(self.engine.config.get('dynamic_energy_threshold', True)))

    switches = ttk.Frame(card, style='Card.TFrame')
    switches.pack(fill='x', padx=18, pady=(12, 4))
    for text, var in [
        ('Увімкнути Smart Understanding', self.smart_mode_var),
        ('Використовувати Ollama для складних фраз', self.ollama_intent_var),
        ('Самонавчання команд', self.autolearn_var),
        ('Автоматично підлаштовувати мікрофон під шум', self.dynamic_energy_var),
    ]:
        ttk.Checkbutton(switches, text=text, variable=var, command=self.save_understanding_settings).pack(anchor='w', pady=5)

    self.confidence_var = tk.DoubleVar(value=float(self.engine.config.get('confidence_threshold', 0.58)))
    self._slider(card, 'Чутливість розпізнавання команд', self.confidence_var, 0.35, 0.90)

    tk.Label(card, text='Спокійна розмова', bg=CARD, fg=ACCENT, font=('Segoe UI', 12, 'bold')).pack(anchor='w', padx=18, pady=(16, 4))
    tk.Label(
        card,
        text='Якщо Джарвіс виконує команду раніше, ніж ви договорили — збільшіть паузу після мовлення. Якщо ловить звук із навушників — збільшіть поріг мікрофона і паузу після озвучки.',
        bg=CARD, fg=MUTED, wraplength=920, justify='left', font=('Segoe UI', 9)
    ).pack(anchor='w', padx=18, pady=(0, 8))

    self.voice_timeout_var_final = tk.IntVar(value=int(self.engine.config.get('voice_timeout_seconds', 7)))
    self.phrase_limit_var_final = tk.IntVar(value=int(self.engine.config.get('phrase_time_limit_seconds', 16)))
    self.pause_after_speech_var_final = tk.DoubleVar(value=float(self.engine.config.get('pause_threshold', self.engine.config.get('voice_pause_threshold', 1.8))))
    self.ignore_after_speech_var_final = tk.DoubleVar(value=float(self.engine.config.get('ignore_after_speech_seconds', 2.8)))

    self._slider(card, 'Чекати початок мовлення, сек', self.voice_timeout_var_final, 3, 15)
    self._slider(card, 'Максимальна довжина однієї команди, сек', self.phrase_limit_var_final, 6, 30)
    self._slider(card, 'Пауза після мовлення, сек — більше = Джарвіс довше чекає', self.pause_after_speech_var_final, 0.8, 4.0)
    self._slider(card, 'Ігнорувати мікрофон після відповіді, сек — захист від ехо', self.ignore_after_speech_var_final, 1.0, 7.0)

    tk.Label(card, text='Мікрофон і шумоподавлення', bg=CARD, fg=ACCENT, font=('Segoe UI', 12, 'bold')).pack(anchor='w', padx=18, pady=(16, 4))
    self.energy_threshold_var_final = tk.IntVar(value=int(float(self.engine.config.get('energy_threshold', 500))))
    self.ambient_noise_var_final = tk.DoubleVar(value=float(self.engine.config.get('ambient_noise_duration', 1.2)))
    self.energy_boost_var_final = tk.DoubleVar(value=float(self.engine.config.get('energy_boost', 1.25)))

    self._slider(card, 'Поріг мікрофона/шуму — більше = менше ловить навушники', self.energy_threshold_var_final, 200, 2000)
    self._slider(card, 'Калібрування шуму при старті, сек', self.ambient_noise_var_final, 0.5, 3.0)
    self._slider(card, 'Запас шумоподавлення після калібрування', self.energy_boost_var_final, 1.0, 2.5)

    buttons = ttk.Frame(card, style='Card.TFrame')
    buttons.pack(fill='x', padx=18, pady=16)
    ttk.Button(buttons, text='Зберегти налаштування', style='Accent.TButton', command=self.save_understanding_settings).pack(side='left', padx=5)
    ttk.Button(buttons, text='Повільніше слухати', command=lambda: _set_calm_listening_preset_patch6(self)).pack(side='left', padx=5)
    ttk.Button(buttons, text='Якщо чує навушники', command=lambda: _set_headset_echo_preset_patch6(self)).pack(side='left', padx=5)
    ttk.Button(buttons, text='Звичайний режим', command=lambda: _set_normal_listening_preset_patch6(self)).pack(side='left', padx=5)

ModernJarvisApp._build_understanding_tab = _build_understanding_tab_patch6_noise

# _set_calm_listening_preset_patch6() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _set_calm_listening_preset_patch6(app):
    try:
        app.voice_timeout_var_final.set(9)
        app.phrase_limit_var_final.set(22)
        app.pause_after_speech_var_final.set(2.4)
        app.ignore_after_speech_var_final.set(3.2)
        app.save_understanding_settings()
        app.set_status('Увімкнено спокійне слухання.')
    except Exception as e:
        app.add_log('Помилка налаштування: ' + str(e))

# _set_headset_echo_preset_patch6() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _set_headset_echo_preset_patch6(app):
    try:
        app.voice_timeout_var_final.set(8)
        app.phrase_limit_var_final.set(18)
        app.pause_after_speech_var_final.set(2.1)
        app.ignore_after_speech_var_final.set(4.5)
        app.energy_threshold_var_final.set(900)
        app.ambient_noise_var_final.set(1.5)
        app.energy_boost_var_final.set(1.6)
        app.dynamic_energy_var.set(True)
        app.save_understanding_settings()
        app.set_status('Увімкнено профіль для навушників: менше самоповторів і шуму.')
    except Exception as e:
        app.add_log('Помилка налаштування навушників: ' + str(e))

# _set_normal_listening_preset_patch6() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _set_normal_listening_preset_patch6(app):
    try:
        app.voice_timeout_var_final.set(7)
        app.phrase_limit_var_final.set(16)
        app.pause_after_speech_var_final.set(1.8)
        app.ignore_after_speech_var_final.set(2.8)
        app.energy_threshold_var_final.set(500)
        app.ambient_noise_var_final.set(1.2)
        app.energy_boost_var_final.set(1.25)
        app.dynamic_energy_var.set(True)
        app.save_understanding_settings()
        app.set_status('Увімкнено звичайний режим слухання.')
    except Exception as e:
        app.add_log('Помилка налаштування: ' + str(e))

_OLD_SAVE_UNDERSTANDING_PATCH6 = ModernJarvisApp.save_understanding_settings

# _save_understanding_settings_patch6() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _save_understanding_settings_patch6(self):
    try:
        if hasattr(self, 'smart_mode_var'):
            self.engine.config['smart_understanding'] = bool(self.smart_mode_var.get())
        if hasattr(self, 'ollama_intent_var'):
            self.engine.config['ollama_intent_enabled'] = bool(self.ollama_intent_var.get())
        if hasattr(self, 'autolearn_var'):
            self.engine.config['auto_learning_enabled'] = bool(self.autolearn_var.get())
        if hasattr(self, 'dynamic_energy_var'):
            self.engine.config['dynamic_energy_threshold'] = bool(self.dynamic_energy_var.get())
        if hasattr(self, 'confidence_var'):
            self.engine.config['confidence_threshold'] = float(self.confidence_var.get())
        if hasattr(self, 'voice_timeout_var_final'):
            self.engine.config['voice_timeout_seconds'] = int(float(self.voice_timeout_var_final.get()))
        if hasattr(self, 'phrase_limit_var_final'):
            val = int(float(self.phrase_limit_var_final.get()))
            self.engine.config['phrase_time_limit_seconds'] = val
            self.engine.config['voice_phrase_time_limit_seconds'] = val
        if hasattr(self, 'pause_after_speech_var_final'):
            pause = round(float(self.pause_after_speech_var_final.get()), 2)
            self.engine.config['pause_threshold'] = pause
            self.engine.config['voice_pause_threshold'] = pause
        if hasattr(self, 'ignore_after_speech_var_final'):
            self.engine.config['ignore_after_speech_seconds'] = round(float(self.ignore_after_speech_var_final.get()), 2)
        if hasattr(self, 'energy_threshold_var_final'):
            self.engine.config['energy_threshold'] = int(float(self.energy_threshold_var_final.get()))
        if hasattr(self, 'ambient_noise_var_final'):
            self.engine.config['ambient_noise_duration'] = round(float(self.ambient_noise_var_final.get()), 2)
        if hasattr(self, 'energy_boost_var_final'):
            self.engine.config['energy_boost'] = round(float(self.energy_boost_var_final.get()), 2)

        self.engine.save_config()
        self.add_log('Налаштування мікрофона збережено. Натисніть Стоп і знову Слухати, щоб вони точно застосувались.')
    except Exception as e:
        self.add_log('Помилка збереження налаштувань мікрофона: ' + str(e))

ModernJarvisApp.save_understanding_settings = _save_understanding_settings_patch6

_OLD_BUILD_UI_PATCH6 = ModernJarvisApp._build_ui

# _build_ui_patch6() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _build_ui_patch6(self):
    try:
        cfg = self.engine.config
        cfg.setdefault('voice_timeout_seconds', 7)
        cfg.setdefault('phrase_time_limit_seconds', 16)
        cfg.setdefault('voice_phrase_time_limit_seconds', cfg.get('phrase_time_limit_seconds', 16))
        cfg.setdefault('pause_threshold', 1.8)
        cfg.setdefault('voice_pause_threshold', cfg.get('pause_threshold', 1.8))
        cfg.setdefault('ignore_after_speech_seconds', 2.8)
        cfg.setdefault('energy_threshold', 500)
        cfg.setdefault('ambient_noise_duration', 1.2)
        cfg.setdefault('energy_boost', 1.25)
        cfg.setdefault('dynamic_energy_threshold', True)
        self.engine.save_config()
    except Exception:
        pass
    _OLD_BUILD_UI_PATCH6(self)
    try:
        self.add_log('Оновлення: додано анти-ехо і налаштування шумоподавлення для мікрофона.')
    except Exception:
        pass

ModernJarvisApp._build_ui = _build_ui_patch6

_MOUSE_STEMS_PATCH7 = [
    'миша', 'мишку', 'миші', 'мыш', 'курсор', 'кнопк', 'клік', 'клик',
    'натисни', 'нажми', 'клацни', 'щелкни', 'прокрути', 'скрол', 'листай'
]

_ASSISTANT_ECHO_MARKERS_PATCH7 = [
    'під час озвучки джарвіса', 'пiд час озвучки джарвiса',
    'во время озвучки джарвиса', 'озвучки джарвіса', 'озвучки джарвиса'
]

# _patch7_has_any() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _patch7_has_any(text: str, words) -> bool:
    t = str(text or '').lower()
    return any(w in t for w in words)

# _patch7_mouse_intent() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _patch7_mouse_intent(text: str) -> Optional[dict]:
    """Розпізнає команди миші до того, як вони можуть потрапити в Google-пошук."""
    t = _clean_smart_44(text) if '_clean_smart_44' in globals() else str(text or '').lower()
    if not t:
        return None

    if _patch7_has_any(t, _ASSISTANT_ECHO_MARKERS_PATCH7):
        return {'intent': 'ignore'}

    right_words = ['праву кнопку', 'правою кнопкою', 'правой кнопкой', 'право кнопкою', 'правый клик', 'правий клік', 'пкм']
    left_words = ['ліву кнопку', 'левой кнопкой', 'лівою кнопкою', 'левый клик', 'лівий клік', 'лкм']
    double_words = ['двічі', 'дважды', 'подвійний', 'двойной', 'double']

    if _patch7_has_any(t, right_words):
        return {'intent': 'mouse_click', 'button': 'right'}
    if _patch7_has_any(t, left_words):
        return {'intent': 'mouse_click', 'button': 'left'}
    if ('клік' in t or 'клик' in t or 'натисни' in t or 'нажми' in t or 'клацни' in t) and _patch7_has_any(t, double_words):
        return {'intent': 'mouse_click', 'button': 'left', 'clicks': 2}

    mouse_related = any(stem in t for stem in ['миша', 'миш', 'курсор'])
    if mouse_related:
        multiplier = 0.45 if any(w in t for w in _SMALL_WORDS_44) else (1.8 if any(w in t for w in _BIG_WORDS_44) else 1.0)
        if 'вліво' in t or 'влево' in t or 'лівіше' in t or 'левее' in t:
            return {'intent': 'mouse_move', 'direction': 'left', 'multiplier': multiplier}
        if 'вправо' in t or 'правіше' in t or 'правее' in t:
            return {'intent': 'mouse_move', 'direction': 'right', 'multiplier': multiplier}
        if 'вгору' in t or 'вверх' in t or 'вище' in t or 'выше' in t:
            return {'intent': 'mouse_move', 'direction': 'up', 'multiplier': multiplier}
        if 'вниз' in t or 'нижче' in t or 'ниже' in t:
            return {'intent': 'mouse_move', 'direction': 'down', 'multiplier': multiplier}
        if 'клік' in t or 'клик' in t or 'натисни' in t or 'нажми' in t or 'клацни' in t:
            return {'intent': 'mouse_click', 'button': 'left'}

    if 'прокрути' in t or 'скрол' in t or 'листай' in t:
        multiplier = 0.5 if any(w in t for w in _SMALL_WORDS_44) else (2.0 if any(w in t for w in _BIG_WORDS_44) else 1.0)
        if 'вгору' in t or 'вверх' in t:
            return {'intent': 'scroll', 'direction': 'up', 'multiplier': multiplier}
        return {'intent': 'scroll', 'direction': 'down', 'multiplier': multiplier}

    return None

_OLD_SMART_INTENT_RULES_PATCH7 = _smart_intent_rules_44

# _smart_intent_rules_patch7() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _smart_intent_rules_patch7(text: str) -> Optional[dict]:
    mouse = _patch7_mouse_intent(text)
    if mouse:
        return mouse
    return _OLD_SMART_INTENT_RULES_PATCH7(text)

_smart_intent_rules_44 = _smart_intent_rules_patch7

_OLD_EXECUTE_SMART_INTENT_PATCH7 = _execute_smart_intent_44

# _execute_smart_intent_patch7() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_smart_intent_patch7(self, intent: dict) -> Optional[CommandResult]:
    if not intent:
        return None
    kind = str(intent.get('intent', ''))

    if kind in ['mouse_move', 'mouse_click', 'scroll']:

        try:
            self.set_input_mode(None)
        except Exception:
            self.input_mode = None

    if kind == 'mouse_click':
        try:
            # import pyautogui — підключає модуль pyautogui для роботи програми.
            import pyautogui
            button = str(intent.get('button', 'left') or 'left').lower()
            clicks = int(float(intent.get('clicks', 1) or 1))
            if button not in ['left', 'right', 'middle']:
                button = 'left'
            pyautogui.click(button=button, clicks=clicks)
            if clicks >= 2:
                return CommandResult(True, 'Так, подвійний клік.')
            if button == 'right':
                return CommandResult(True, 'Так, натискаю праву кнопку миші.')
            return CommandResult(True, 'Так, натискаю ліву кнопку миші.')
        except Exception as e:
            return CommandResult(False, f'Не вдалося натиснути мишкою: {e}')

    return _OLD_EXECUTE_SMART_INTENT_PATCH7(self, intent)

_execute_smart_intent_44 = _execute_smart_intent_patch7

_OLD_CONTINUE_CONTEXT_PATCH7 = JarvisEngine.continue_context_input

# _continue_context_input_patch7() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _continue_context_input_patch7(self, text: str) -> Optional[CommandResult]:
    mode = getattr(self, 'input_mode', None)
    if mode in ['google_search', 'youtube_search']:

        return None
    return _OLD_CONTINUE_CONTEXT_PATCH7(self, text)

JarvisEngine.continue_context_input = _continue_context_input_patch7

_OLD_TRY_SEARCH_COMMANDS_PATCH7 = JarvisEngine.try_search_commands

# _try_search_commands_patch7() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _try_search_commands_patch7(self, text: str) -> Optional[CommandResult]:
    t = str(text or '').lower()

    if any(stem in t for stem in ['миша', 'миш', 'курсор', 'кнопк', 'клік', 'клик', 'прокрути', 'скрол', 'листай']):
        return None
    return _OLD_TRY_SEARCH_COMMANDS_PATCH7(self, text)

JarvisEngine.try_search_commands = _try_search_commands_patch7

_OLD_J6_ECHO_FUNC_PATCH7 = _j6_is_echo_phrase if '_j6_is_echo_phrase' in globals() else None

# _j6_is_echo_phrase_patch7() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _j6_is_echo_phrase_patch7(text: str) -> bool:
    t = str(text or '').lower()
    if _patch7_has_any(t, _ASSISTANT_ECHO_MARKERS_PATCH7):
        return True
    if _OLD_J6_ECHO_FUNC_PATCH7:
        return _OLD_J6_ECHO_FUNC_PATCH7(text)
    return False

_j6_is_echo_phrase = _j6_is_echo_phrase_patch7

# _jarvis_keep_male_voices_only() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_keep_male_voices_only():
    try:
        bad = [("po"+"lina"), ("sv"+"etlana"), ("je"+"nny"), ("ka"+"tja"), ("zo"+"fia"), ("de"+"nise"), ("el"+"vira"), ("el"+"sa"), "female", "жіноч", "женск"]
        for _lang, _data in list(JARVIS_46_LANGUAGES.items()):
            voices = _data.get("voices", {})
            filtered = {}
            for title, vid in list(voices.items()):
                s = (str(title) + " " + str(vid)).lower()
                if any(x in s for x in bad):
                    continue
                filtered[title] = vid
            if filtered:
                _data["voices"] = filtered
        DEFAULT_CONFIG["edge_tts_voice"] = "uk-UA-OstapNeural"
    except Exception:
        pass

_jarvis_keep_male_voices_only()

_OLD_LOAD_CONFIG_LOGIN_PATCH = JarvisEngine.load_config

# _load_config_login_patch() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _load_config_login_patch(self):
    cfg = _OLD_LOAD_CONFIG_LOGIN_PATCH(self)
    v = str(cfg.get("edge_tts_voice", "")).lower()
    if any(x in v for x in [("po"+"lina"), ("sv"+"etlana"), ("je"+"nny"), ("ka"+"tja"), ("zo"+"fia"), ("de"+"nise"), ("el"+"vira"), ("el"+"sa")]):
        cfg["edge_tts_voice"] = "uk-UA-OstapNeural"
    return cfg

JarvisEngine.load_config = _load_config_login_patch

_OLD_EXECUTE_LOGIN_PATCH = JarvisEngine.execute

# _execute_login_patch() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_login_patch(self, raw_text: str):
    t = str(raw_text or "").lower()
    if any(x in t for x in ["голос Ostap", "змінити голос", ("po"+"lina"), "остап"]):
        self.config["edge_tts_voice"] = "uk-UA-OstapNeural"
        self.save_config()
        return CommandResult(True, "У цій версії залишено чоловічий український голос Ostap.")
    if any(x in t for x in ["disabled_feature", "підтвердження ризик", "disabled_feature", "disabled_panel", "disabled_panel"]):
        return CommandResult(True, "Цю службову команду прибрано з інтерфейсу програми.")
    return _OLD_EXECUTE_LOGIN_PATCH(self, raw_text)

JarvisEngine.execute = _execute_login_patch

# USERS_PATH — файл, у якому зберігаються зареєстровані користувачі.
USERS_PATH = BASE_DIR / "jarvis_users.json"
# REMEMBER_PATH — файл для функції “Запам’ятати мене”.
REMEMBER_PATH = BASE_DIR / "jarvis_remember.json"

# _jarvis_hash_password() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_hash_password(password: str, salt: str) -> str:
    """Створює хеш пароля, щоб не зберігати пароль відкритим текстом."""
    return hashlib.sha256((salt + str(password)).encode("utf-8")).hexdigest()

# _jarvis_load_users() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_load_users() -> dict:
    """Завантажує список зареєстрованих користувачів."""
    users = read_json(USERS_PATH, {"users": {}})
    users.setdefault("users", {})
    return users

# _jarvis_has_users() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_has_users() -> bool:
    """Перевіряє, чи вже є хоча б один користувач."""
    return bool(_jarvis_load_users().get("users"))

# _jarvis_check_user() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_check_user(username: str, password: str) -> bool:
    """Перевіряє ім'я користувача і пароль під час входу."""
    data = _jarvis_load_users().get("users", {}).get(str(username).strip())
    if not data:
        return False
    return data.get("password_hash") == _jarvis_hash_password(password, data.get("salt", ""))

# _jarvis_valid_username() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_valid_username(username: str) -> bool:
    """Ім'я: українські, російські, англійські літери, цифри, _ . -"""
    username = str(username).strip()
    return bool(re.fullmatch(r"[A-Za-zА-Яа-яІіЇїЄєҐґЁё0-9_.-]{2,24}", username))

# _jarvis_valid_password() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_valid_password(password: str) -> bool:
    """Пароль: англійські літери, цифри і прості символи."""
    password = str(password)
    return bool(re.fullmatch(r"[A-Za-z0-9_@#$%!?\-.]{4,32}".replace('\u001f',''), password))

# _jarvis_register_user() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _jarvis_register_user(username: str, password: str, password2: str):
    """Створює нового користувача і записує його в jarvis_users.json."""
    username = str(username).strip()
    password = str(password)
    password2 = str(password2)
    if not _jarvis_valid_username(username):
        return False, "Ім'я: 2–24 символи. Можна літери, цифри, _ . -"
    if not _jarvis_valid_password(password):
        return False, "Пароль: 4–32 символи. Англійські літери, цифри, _ @ # $ % ! ? -"
    if password != password2:
        return False, "Паролі не збігаються."
    users_data = _jarvis_load_users()
    if username in users_data["users"]:
        return False, "Такий користувач уже існує."
    salt = secrets.token_hex(16)
    users_data["users"][username] = {
        "salt": salt,
        "password_hash": _jarvis_hash_password(password, salt)
    }
    write_json(USERS_PATH, users_data)
    return True, "Користувача створено. Тепер можна увійти."

# Клас JarvisRegisterWindow — окрема частина програми, яка відповідає за свою ділянку роботи.
class JarvisRegisterWindow(tk.Toplevel):
    """Окреме вікно реєстрації нового користувача."""
    # __init__() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.password_visible = False
        self.title("Реєстрація")
        self.geometry("620x520")
        self.minsize(620, 520)
        self.resizable(False, False)
        self.configure(bg="#070b1a")
        self.transient(parent)
        self.grab_set()

        x = parent.winfo_x() + 45
        y = parent.winfo_y() + 45
        self.geometry(f"620x520+{x}+{y}")

        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.password2_var = tk.StringVar()

        self.canvas = tk.Canvas(self, width=620, height=520, bg="#070b1a", highlightthickness=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.canvas.create_rectangle(34, 32, 586, 488, fill="#121a33", outline="#24304f", width=1)
        self.canvas.create_text(62, 68, anchor="nw", text="РЕЄСТРАЦІЯ", fill="#ffffff", font=("Segoe UI", 28, "bold"))
        self.canvas.create_text(64, 116, anchor="nw", text="Створіть користувача для входу в Джарвіс", fill="#a8b3cf", font=("Segoe UI", 11))

        self._label("Ім'я користувача", 64, 160)
        self.user_entry = self._entry(self.username_var, 64, 188, 492)
        self.canvas.create_text(64, 226, anchor="nw", text="Можна українські, російські, англійські літери, цифри, _ . -", fill="#a8b3cf", font=("Segoe UI", 9))

        self._label("Пароль", 64, 255)
        self.pass_entry = self._entry(self.password_var, 64, 283, 420, show="*")
        self.eye_btn = self._button("Показати", self.toggle_password, 498, 283, 70, 34, bg="#1b2440")

        self._label("Повторіть пароль", 64, 325)
        self.pass2_entry = self._entry(self.password2_var, 64, 353, 492, show="*")
        self.canvas.create_text(64, 391, anchor="nw", text="Пароль: англійські літери, цифри та _ @ # $ % ! ? -", fill="#a8b3cf", font=("Segoe UI", 9))

        self._button("Створити акаунт", self.create_account, 64, 425, 240, 42, bg="#6366f1")
        self._button("Скасувати", self.destroy, 326, 425, 240, 42, bg="#1b2440")

        self.bind("<Return>", lambda e: self.create_account())
        self.after(100, self.user_entry.focus_set)
        self.lift()

    # _label() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _label(self, text, x, y):
        self.canvas.create_text(x, y, anchor="nw", text=text, fill="#e5eefc", font=("Segoe UI", 11, "bold"))

    # _entry() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _entry(self, var, x, y, width, show=""):
        ent = tk.Entry(self, textvariable=var, show=show, bg="#050816", fg="#e5eefc",
                       insertbackground="#ffffff", relief="flat", font=("Segoe UI", 13))
        self.canvas.create_window(x, y, anchor="nw", width=width, height=36, window=ent)
        return ent

    # _button() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _button(self, text, command, x, y, w, h, bg):
        btn = tk.Button(self, text=text, command=command, bg=bg, fg="#ffffff",
                        activebackground="#7c70ff", activeforeground="#ffffff",
                        relief="flat", font=("Segoe UI", 10, "bold"), cursor="hand2")
        self.canvas.create_window(x, y, anchor="nw", width=w, height=h, window=btn)
        return btn

    # toggle_password() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def toggle_password(self):
        self.password_visible = not self.password_visible
        show_value = "" if self.password_visible else "*"
        self.pass_entry.config(show=show_value)
        self.pass2_entry.config(show=show_value)
        self.eye_btn.config(text="Сховати" if self.password_visible else "Показати")

    # create_account() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def create_account(self):
        ok, msg = _jarvis_register_user(self.username_var.get(), self.password_var.get(), self.password2_var.get())
        if ok:
            messagebox.showinfo("Реєстрація", msg, parent=self)
            self.parent.username_var.set(self.username_var.get().strip())
            self.parent.password_var.set("")
            self.destroy()
            self.parent.after(100, self.parent.pass_entry.focus_set)
        else:
            messagebox.showwarning("Реєстрація", msg, parent=self)

# Клас JarvisLoginWindow — окрема частина програми, яка відповідає за свою ділянку роботи.
class JarvisLoginWindow(tk.Tk):
    """Стартове вікно входу перед запуском основного інтерфейсу."""
    # __init__() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def __init__(self):
        super().__init__()
        self.result = False
        self.password_visible = False
        self.title("Вхід до Джарвіса")
        self.geometry("660x540")
        self.minsize(660, 540)
        self.resizable(False, False)
        self.configure(bg="#070b1a")
        self.update_idletasks()
        self.geometry(f"660x540+{(self.winfo_screenwidth()//2)-330}+{(self.winfo_screenheight()//2)-270}")

        saved = read_json(REMEMBER_PATH, {})
        remembered_user = saved.get("username", "") if saved.get("remember") else ""

        self.username_var = tk.StringVar(value=remembered_user)
        self.password_var = tk.StringVar()
        self.remember_var = tk.BooleanVar(value=bool(remembered_user))

        self.canvas = tk.Canvas(self, width=660, height=540, bg="#070b1a", highlightthickness=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.canvas.create_rectangle(36, 34, 624, 506, fill="#121a33", outline="#24304f", width=1)
        self.canvas.create_text(70, 74, anchor="nw", text="ДЖАРВІС", fill="#ffffff", font=("Segoe UI", 34, "bold"))
        self.canvas.create_text(72, 128, anchor="nw", text="Вхід до голосового помічника", fill="#a8b3cf", font=("Segoe UI", 12))

        self._label("Ім'я користувача", 72, 180)
        self.user_entry = self._entry(self.username_var, 72, 210, 516)

        self._label("Пароль", 72, 265)
        self.pass_entry = self._entry(self.password_var, 72, 295, 420, show="*")
        self.eye_btn = self._button("Показати", self.toggle_password, 506, 295, 82, 38, bg="#1b2440")

        chk = tk.Checkbutton(self, text="Запам'ятати мене", variable=self.remember_var,
                             bg="#121a33", fg="#e5eefc", selectcolor="#050816",
                             activebackground="#121a33", activeforeground="#e5eefc",
                             font=("Segoe UI", 10), relief="flat")
        self.canvas.create_window(72, 350, anchor="nw", width=220, height=30, window=chk)

        self._button("Увійти", self.login, 72, 400, 245, 44, bg="#6366f1")
        self._button("Зареєструватися", self.open_register, 343, 400, 245, 44, bg="#1b2440")

        self.canvas.create_text(72, 466, anchor="nw", text="Якщо акаунта ще немає, натисніть «Зареєструватися».", fill="#a8b3cf", font=("Segoe UI", 9))

        self.bind("<Return>", lambda e: self.login())
        self.after(150, lambda: (self.pass_entry if remembered_user else self.user_entry).focus_set())
        self.lift()
        self.deiconify()

    # _label() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _label(self, text, x, y):
        self.canvas.create_text(x, y, anchor="nw", text=text, fill="#e5eefc", font=("Segoe UI", 11, "bold"))

    # _entry() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _entry(self, var, x, y, width, show=""):
        ent = tk.Entry(self, textvariable=var, show=show, bg="#050816", fg="#e5eefc",
                       insertbackground="#ffffff", relief="flat", font=("Segoe UI", 13))
        self.canvas.create_window(x, y, anchor="nw", width=width, height=38, window=ent)
        return ent

    # _button() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def _button(self, text, command, x, y, w, h, bg):
        btn = tk.Button(self, text=text, command=command, bg=bg, fg="#ffffff",
                        activebackground="#7c70ff", activeforeground="#ffffff",
                        relief="flat", font=("Segoe UI", 11, "bold"), cursor="hand2")
        self.canvas.create_window(x, y, anchor="nw", width=w, height=h, window=btn)
        return btn

    # toggle_password() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def toggle_password(self):
        self.password_visible = not self.password_visible
        self.pass_entry.config(show="" if self.password_visible else "*")
        self.eye_btn.config(text="Сховати" if self.password_visible else "Показати")

    # open_register() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def open_register(self):
        JarvisRegisterWindow(self)

    # login() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
    def login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get()
        if not _jarvis_has_users():
            messagebox.showinfo("Вхід", "Спочатку зареєструйте нового користувача.", parent=self)
            self.open_register()
            return
        if not username or not password:
            messagebox.showwarning("Вхід", "Введіть ім'я користувача і пароль.", parent=self)
            return
        if _jarvis_check_user(username, password):
            write_json(REMEMBER_PATH, {"remember": bool(self.remember_var.get()), "username": username if self.remember_var.get() else ""})
            self.result = True
            self.destroy()
        else:
            messagebox.showerror("Помилка входу", "Неправильне ім'я користувача або пароль.", parent=self)

_CONTEXT_COMMAND_WORDS_48 = [
    'відкрий', 'відкрити', 'запусти', 'запустити', 'открой', 'открыть', 'open', 'start',
    'введи', 'надрукуй', 'напиши в блокнот', 'запиши в блокнот',
    'калькулятор', 'блокнот', 'завершити', 'закрийся', 'вийти', 'стоп', 'слухай', 'спи'
]

# _is_mouse_or_scroll_48() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _is_mouse_or_scroll_48(text: str) -> bool:
    t = str(text or '').lower()

    directions = ['вліво', 'влево', 'ліворуч', 'вправо', 'праворуч', 'вгору', 'вверх', 'вниз']
    mouse_words = ['миша', 'мишку', 'мышка', 'мышку', 'курсор']
    click_words = ['клік', 'клик', 'клацни', 'натисни мишкою', 'ліва кнопка', 'права кнопка']
    scroll_words = ['скрол', 'прокрути', 'листай']
    if any(w in t for w in scroll_words):
        return True
    if any(w in t for w in click_words):
        return True
    if any(w in t for w in mouse_words) and any(d in t for d in directions):
        return True

    if any(d in t for d in directions) and not any(x in t for x in ['купити', 'ціна', 'цена', 'огляд', 'обзор', 'модель']):
        return True
    return False

# _execute_mouse_without_context_reset_48() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_mouse_without_context_reset_48(self, text: str) -> Optional[CommandResult]:
    intent = None
    try:
        if '_patch7_mouse_intent' in globals():
            intent = _patch7_mouse_intent(text)
        if not intent and '_smart_intent_rules_44' in globals():
            tmp = _smart_intent_rules_44(text)
            if tmp and str(tmp.get('intent', '')) in ['mouse_move', 'mouse_click', 'scroll']:
                intent = tmp
    except Exception:
        intent = None
    if not intent:
        return None
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
        kind = str(intent.get('intent', ''))
        if kind == 'mouse_move':
            direction = str(intent.get('direction', ''))
            mult = float(intent.get('multiplier', 1.0) or 1.0)
            x = int(float(self.config.get('mouse_step_x', 260)) * mult)
            y = int(float(self.config.get('mouse_step_y', 220)) * mult)
            if direction == 'left':
                pyautogui.moveRel(-x, 0, duration=0.15)
                return CommandResult(True, 'Так, рухаю мишку вліво.')
            if direction == 'right':
                pyautogui.moveRel(x, 0, duration=0.15)
                return CommandResult(True, 'Так, рухаю мишку вправо.')
            if direction == 'up':
                pyautogui.moveRel(0, -y, duration=0.15)
                return CommandResult(True, 'Так, рухаю мишку вгору.')
            if direction == 'down':
                pyautogui.moveRel(0, y, duration=0.15)
                return CommandResult(True, 'Так, рухаю мишку вниз.')
        if kind == 'mouse_click':
            button = str(intent.get('button', 'left') or 'left').lower()
            clicks = int(float(intent.get('clicks', 1) or 1))
            if button not in ['left', 'right', 'middle']:
                button = 'left'
            pyautogui.click(button=button, clicks=clicks)
            if clicks >= 2:
                return CommandResult(True, 'Так, подвійний клік.')
            if button == 'right':
                return CommandResult(True, 'Так, натискаю праву кнопку миші.')
            return CommandResult(True, 'Так, натискаю ліву кнопку миші.')
        if kind == 'scroll':
            direction = str(intent.get('direction', 'down'))
            mult = float(intent.get('multiplier', 1.0) or 1.0)
            base = int(self.config.get('scroll_up_amount' if direction == 'up' else 'scroll_down_amount', 8))
            amount = max(1, int(base * mult))
            pyautogui.scroll(amount if direction == 'up' else -amount)
            return CommandResult(True, f"Так, прокручую {'вгору' if direction == 'up' else 'вниз'}.")
    except Exception as e:
        return CommandResult(False, f'Не вдалося виконати команду миші: {e}')
    return None

_OLD_CONTINUE_CONTEXT_PATCH48 = JarvisEngine.continue_context_input

# _continue_context_input_patch48() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _continue_context_input_patch48(self, text: str) -> Optional[CommandResult]:
    mode = getattr(self, 'input_mode', None)
    if mode not in ['google_search', 'youtube_search']:
        return _OLD_CONTINUE_CONTEXT_PATCH48(self, text)
    if time.time() > getattr(self, 'input_expires', 0):
        self.set_input_mode(None)
        return None

    raw_query = str(text or '').strip()
    if not raw_query:
        return None

    if _is_mouse_or_scroll_48(raw_query):
        res = _execute_mouse_without_context_reset_48(self, raw_query)
        if res:

            self.set_input_mode(mode)
            return res

    t = raw_query.lower()

    if any(w in t for w in _CONTEXT_COMMAND_WORDS_48):
        return None

    if mode == 'youtube_search':
        url = 'https://www.youtube.com/results?search_query=' + urllib.parse.quote(raw_query)
        BrowserLauncher.open_url(url, self.config.get('preferred_browser', 'Opera GX'))
        self.set_input_mode('youtube_search')
        return CommandResult(True, f'Так, шукаю на YouTube: {raw_query}.')

    if mode == 'google_search':
        url = 'https://www.google.com/search?q=' + urllib.parse.quote(raw_query)
        BrowserLauncher.open_url(url, self.config.get('preferred_browser', 'Opera GX'))
        self.set_input_mode('google_search')
        return CommandResult(True, f'Так, шукаю в Google: {raw_query}.')

    return None

JarvisEngine.continue_context_input = _continue_context_input_patch48

_OLD_EXECUTE_SMART_INTENT_PATCH48 = _execute_smart_intent_44

# _execute_smart_intent_patch48() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_smart_intent_patch48(self, intent: dict) -> Optional[CommandResult]:
    if intent and str(intent.get('intent', '')) in ['mouse_move', 'mouse_click', 'scroll']:
        old_mode = getattr(self, 'input_mode', None)
        old_expires = getattr(self, 'input_expires', 0)
        res = _execute_mouse_without_context_reset_48(self, str(intent))
        if not res:
            res = _OLD_EXECUTE_SMART_INTENT_PATCH48(self, intent)

        if old_mode in ['google_search', 'youtube_search'] and time.time() <= old_expires:
            self.input_mode = old_mode
            self.input_expires = old_expires
        return res
    return _OLD_EXECUTE_SMART_INTENT_PATCH48(self, intent)

_execute_smart_intent_44 = _execute_smart_intent_patch48

_OLD_EXECUTE_INNER_PATCH48 = JarvisEngine._execute_inner

# _execute_inner_patch48() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _execute_inner_patch48(self, raw_text: str, text: str) -> CommandResult:
    mode = getattr(self, 'input_mode', None)
    if mode in ['google_search', 'youtube_search'] and time.time() <= getattr(self, 'input_expires', 0):
        ctx = self.continue_context_input(text)
        if ctx:
            return ctx
    return _OLD_EXECUTE_INNER_PATCH48(self, raw_text, text)

JarvisEngine._execute_inner = _execute_inner_patch48

try:
    for _data in JARVIS_46_LANGUAGES.values():
        voices = _data.get("voices", {})
        _data["voices"] = {
            name: vid for name, vid in voices.items()
            if not any(x in (name + " " + vid).lower() for x in [
                ("po"+"lina"), ("sv"+"etlana"), ("je"+"nny"), ("ka"+"tja"), ("zo"+"fia"), ("de"+"nise"), ("el"+"vira"), ("el"+"sa"), "жіноч", "женск", "female"
            ])
        } or {"Чоловічий — Ostap": "uk-UA-OstapNeural"}
except Exception:
    pass

_OLD_FINAL_LOAD_CONFIG_CLEAN = JarvisEngine.load_config

# _final_load_config_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_load_config_clean(self):
    cfg = _OLD_FINAL_LOAD_CONFIG_CLEAN(self)
    bad_voice = str(cfg.get("edge_tts_voice", "")).lower()
    if any(x in bad_voice for x in [("po"+"lina"), ("sv"+"etlana"), ("je"+"nny"), ("ka"+"tja"), ("zo"+"fia"), ("de"+"nise"), ("el"+"vira"), ("el"+"sa")]):
        cfg["edge_tts_voice"] = "uk-UA-OstapNeural"
    cfg["edge_tts_voice"] = cfg.get("edge_tts_voice") or "uk-UA-OstapNeural"
    cfg["safe_mode"] = False
    cfg["safe_mode_enabled"] = False
    cfg["confirm_actions"] = False
    cfg["confirm_risky_actions"] = False
    cfg["mini_mode_enabled"] = False
    cfg["screen_vision_enabled"] = False
    return cfg

JarvisEngine.load_config = _final_load_config_clean

_OLD_FINAL_EXECUTE_CLEAN = JarvisEngine.execute

# _final_execute_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_execute_clean(self, raw_text: str):
    t = str(raw_text or "").lower()
    if any(x in t for x in ["голос Ostap", "змінити голос", ("po"+"lina"), "остап"]):
        self.config["edge_tts_voice"] = "uk-UA-OstapNeural"
        self.save_config()
        return CommandResult(True, "У цій версії використовується український голос Ostap.")
    if any(x in t for x in ["disabled_feature", "підтвердження ризик", "disabled_feature", "disabled_panel", "disabled_panel"]):
        return CommandResult(True, "Цю службову функцію прибрано з фінальної версії.")
    return _OLD_FINAL_EXECUTE_CLEAN(self, raw_text)

JarvisEngine.execute = _final_execute_clean

# _final_build_settings_tab_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_build_settings_tab_clean(self):
    card = self._card(self.tab_settings, "Налаштування", "Основні параметри системи та підключення Ollama.")
    card.pack(fill="both", expand=True, padx=12, pady=12)
    self.browser_var = tk.StringVar(value=self.engine.config.get("preferred_browser", "Opera GX"))
    self.model_var = tk.StringVar(value=self.engine.config.get("ollama_model", "gemma3:1b"))
    form = ttk.Frame(card, style="Card.TFrame")
    form.pack(fill="x", padx=18, pady=12)
    form.columnconfigure(1, weight=1)
    self._row_combo(form, 0, "Основний браузер", self.browser_var, ["Opera GX", "Chrome", "Edge", "Firefox", "Brave"], self.sync_settings_from_ui)
    self._row_entry(form, 1, "Модель Ollama", self.model_var)
    b = ttk.Frame(card, style="Card.TFrame")
    b.pack(fill="x", padx=18, pady=12)
    ttk.Button(b, text="Перевірити Ollama", command=self.check_ollama_button).pack(side="left", padx=5)
    ttk.Button(b, text="Сканувати весь ПК", style="Accent.TButton", command=self.scan_computer).pack(side="left", padx=5)
    ttk.Button(b, text="Показати знайдене", command=self.show_installed_apps).pack(side="left", padx=5)
    ttk.Button(b, text="Зберегти", style="Accent.TButton", command=self.save_general_settings).pack(side="left", padx=5)

try:
    ModernJarvisApp._build_settings_tab = _final_build_settings_tab_clean
except Exception:
    pass

# _final_pretty_analytics_text_clean() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_pretty_analytics_text_clean(self):
    try:
        total = int(self.stats.get("commands", 0)) if hasattr(self, "stats") else 0
        ok = int(self.stats.get("ok", 0)) if hasattr(self, "stats") else 0
        fail = int(self.stats.get("fail", 0)) if hasattr(self, "stats") else 0
    except Exception:
        total = ok = fail = 0
    cfg = getattr(self.engine, "config", {}) if hasattr(self, "engine") else {}
    return (
        "АНАЛІТИКА ДЖАРВІСА\n"
        "────────────────────────────────────────\n\n"
        f"Команди у цій сесії: {total}\n"
        f"Успішно виконано: {ok}\n"
        f"Не розпізнано / помилки: {fail}\n\n"
        "Поточні налаштування:\n"
        f"  • Голос: {cfg.get('edge_tts_voice', 'uk-UA-OstapNeural')}\n"
        f"  • Мова розпізнавання: {cfg.get('speech_language', 'uk-UA')}\n"
        f"  • Ollama модель: {cfg.get('ollama_model', 'gemma3:1b')}\n\n"
        "Останні дії дивіться у вкладці Чат або у файлі історії команд.\n"
    )

try:
    _final_pretty_analytics_text = _final_pretty_analytics_text_clean
except Exception:
    pass

# _final_screenshot_only() — допоміжна функція, яка виконує окрему дію в роботі Джарвіса.
def _final_screenshot_only(self) -> CommandResult:
    try:
        # import pyautogui — підключає модуль pyautogui для роботи програми.
        import pyautogui
        target_dir = Path.home() / "Desktop" / "Jarvis"
        target_dir.mkdir(parents=True, exist_ok=True)
        filename = "screen_" + _dt.datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
        target = target_dir / filename
        img = pyautogui.screenshot()
        img.save(target)
        try:
            img.save(SCREENSHOT_PATH)
        except Exception:
            pass
        return CommandResult(True, f"Скріншот зроблено і збережено: {target}", speak=False)
    except Exception as e:
        return CommandResult(False, f"Не вдалося зробити скріншот: {e}", speak=False)

JarvisEngine.screen_analyze = _final_screenshot_only

if __name__ == "__main__":
    try:
        login = JarvisLoginWindow()
        login.mainloop()
        if not getattr(login, "result", False):
            raise SystemExit
        app = ModernJarvisApp()
        app.mainloop()
    except SystemExit:
        pass
    except Exception:
        # import traceback — підключає модуль traceback для роботи програми.
        import traceback
        err = traceback.format_exc()
        err_path = Path(__file__).resolve().parent / "jarvis_start_error.txt"
        try:
            err_path.write_text(err, encoding="utf-8")
        except Exception:
            pass
        print(err)
        input("\nПомилка запуску. Натисніть Enter, щоб закрити...")
