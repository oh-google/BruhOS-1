import math
import random
import shutil
import urllib.parse
import webbrowser
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk


try:
    import cv2
except Exception:
    cv2 = None

try:
    from PIL import Image, ImageTk
except Exception:
    Image = None
    ImageTk = None


ROOT_DIR = Path(__file__).resolve().parent
DRIVES_DIR = ROOT_DIR / "drives"
A_DRIVE = DRIVES_DIR / "A"
B_DRIVE = DRIVES_DIR / "B"
C_DRIVE = DRIVES_DIR / "C"

SYSTEM_DIR = A_DRIVE / "BRUHOS"
FONTS_DIR = A_DRIVE / "fontpan"
SETUP_DIR = A_DRIVE / "Setup"
ICONS_DIR = SYSTEM_DIR / "icons"
ACCESSORIES_DIR = B_DRIVE / "Accessories"
INSTALLED_DIR = B_DRIVE / "Installed"
APPLE_DIR = B_DRIVE / "Apple"
NEO_DIR = B_DRIVE / "Neo by LucienCO"
USER_DATA_DIR = C_DRIVE / "DATA"
NOTES_DIR = USER_DATA_DIR / "Notes"
PHOTOS_DIR = USER_DATA_DIR / "Photos"
VIDEOS_DIR = USER_DATA_DIR / "Videos"
PAGES_RECENTS_FILE = SYSTEM_DIR / "pages_recent.txt"
NUMBERS_RECENTS_FILE = SYSTEM_DIR / "numbers_recent.txt"
NEO_RECENTS_FILE = SYSTEM_DIR / "neo_recent_tabs.txt"
NEO_FAVORITES_FILE = SYSTEM_DIR / "neo_favorites.txt"
BUILD_LABEL = "Pre-release build 1000a"
GITHUB_URL = "https://github.com/oh-google"
TERMINAL_COPYRIGHT = "(c) 2026 Pluh Technologies"
TERMINAL_SCRIPT_DEPTH_LIMIT = 6
NEO_HOME_LABEL = "Neo Web by LucienCO"
NEO_HOME_TEXT = "https://neo.bruhos/home"

APPLE_INSTALLERS = {
    "iTunes.installer": "Installs iTunes into B:\\Installed.\n",
    "Essentials.installer": "Installs Apple Business Essentials into B:\\Installed.\n",
    "Keynote.installer": "Installs Keynote into B:\\Installed for .pptx editing.\n",
    "Numbers.installer": "Installs Numbers into B:\\Installed for .xlsx editing.\n",
    "Pages.installer": "Installs Pages into B:\\Installed for .docx editing.\n",
}

NEO_INSTALLERS = {
    "Neo Web.installer": "Installs Neo Web by LucienCO into B:\\Installed.\n",
}

INSTALLER_TARGETS = {
    "itunes.installer": {
        "display_name": "iTunes",
        "target_name": "iTunes.py",
        "contents": "bruh = 1\napp_name = 'iTunes'\nvendor = 'Apple'\n",
    },
    "essentials.installer": {
        "display_name": "Essentials",
        "target_name": "Essentials.py",
        "contents": "bruh = 1\napp_name = 'Essentials'\nvendor = 'Apple'\n",
    },
    "keynote.installer": {
        "display_name": "Keynote",
        "target_name": "Keynote.py",
        "contents": "bruh = 1\napp_name = 'Keynote'\nvendor = 'Apple'\nopens = '.pptx'\n",
    },
    "numbers.installer": {
        "display_name": "Numbers",
        "target_name": "Numbers.py",
        "contents": "bruh = 1\napp_name = 'Numbers'\nvendor = 'Apple'\nopens = '.xlsx'\n",
    },
    "pages.installer": {
        "display_name": "Pages",
        "target_name": "Pages.py",
        "contents": "bruh = 1\napp_name = 'Pages'\nvendor = 'Apple'\nopens = '.docx'\n",
    },
    "neo web.installer": {
        "display_name": "Neo Web",
        "target_name": "Neo Web.py",
        "contents": "bruh = 1\napp_name = 'Neo Web'\nvendor = 'LucienCO'\nopens = '.url'\n",
    },
}


def ensure_demo_file(path, contents):
    if not path.exists():
        path.write_text(contents, encoding="utf-8")


def replace_file(path, contents):
    path.write_text(contents, encoding="utf-8")


def clear_directory_contents(path):
    if not path.exists():
        return
    for child in path.iterdir():
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()


def write_setup_ini(owner_name="Owner", computer_name="BruhOS PC"):
    (SETUP_DIR / "setup.ini").write_text(
        "[BruhOS]\n"
        "version=2\n"
        "window_style=retro\n"
        f"owner={owner_name}\n"
        f"computer_name={computer_name}\n",
        encoding="utf-8",
    )


def read_setup_ini_values():
    values = {"owner": "Owner", "computer_name": "BruhOS PC"}
    setup_file = SETUP_DIR / "setup.ini"
    if not setup_file.exists():
        return values
    try:
        for line in setup_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            stripped = line.strip()
            if "=" not in stripped or stripped.startswith("["):
                continue
            key, value = stripped.split("=", 1)
            values[key.strip().lower()] = value.strip()
    except OSError:
        return values
    return values


def reset_user_drives():
    B_DRIVE.mkdir(parents=True, exist_ok=True)
    ACCESSORIES_DIR.mkdir(parents=True, exist_ok=True)
    INSTALLED_DIR.mkdir(parents=True, exist_ok=True)

    for child in B_DRIVE.iterdir():
        if child == ACCESSORIES_DIR:
            clear_directory_contents(child)
            continue
        if child == INSTALLED_DIR:
            clear_directory_contents(child)
            continue
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()

    if C_DRIVE.exists():
        shutil.rmtree(C_DRIVE)


def setup_vm_drives():
    for folder in (
        A_DRIVE,
        B_DRIVE,
        C_DRIVE,
        SYSTEM_DIR,
        FONTS_DIR,
        SETUP_DIR,
        ICONS_DIR,
        ACCESSORIES_DIR,
        INSTALLED_DIR,
        APPLE_DIR,
        NEO_DIR,
        USER_DATA_DIR,
        NOTES_DIR,
        PHOTOS_DIR,
        VIDEOS_DIR,
    ):
        folder.mkdir(parents=True, exist_ok=True)

    ensure_demo_file(
        SYSTEM_DIR / "readme.txt",
        "BruhOS system area.\nStore future assets, icons, and sound settings here.\n",
    )
    ensure_demo_file(FONTS_DIR / "pixel_font.txt", "Placeholder font manifest for BruhOS.\n")
    if not (SETUP_DIR / "setup.ini").exists():
        write_setup_ini()
    replace_file(
        ACCESSORIES_DIR / "Text Editor.py",
        "bruh = 1\n\n# BruhOS accessory placeholder\nprint('Text Editor app')\n",
    )
    replace_file(
        ACCESSORIES_DIR / "Notepad.py",
        "bruh = 1\n\n# BruhOS accessory placeholder\nprint('Notepad app')\n",
    )
    replace_file(
        ACCESSORIES_DIR / "Games.py",
        "bruh = 1\n\n# BruhOS accessory placeholder\nprint('Games app')\n",
    )
    replace_file(
        ACCESSORIES_DIR / "Clock.py",
        "bruh = 1\n\n# BruhOS accessory placeholder\nprint('Clock app')\n",
    )
    replace_file(
        ACCESSORIES_DIR / "Camera.py",
        "bruh = 1\n\n# BruhOS accessory placeholder\nprint('Camera app')\n",
    )
    replace_file(
        ACCESSORIES_DIR / "Terminal.py",
        "bruh = 1\napp_name = 'Terminal'\n\n# BruhOS accessory placeholder\nprint('Terminal app')\n",
    )
    replace_file(
        APPLE_DIR / "Apple Install Guide.txt",
        (
            "Apple app installers live in this folder.\n"
            "Open one of the .installer files to install that app into B:\\Installed.\n"
            "Installed apps are not kept during a BruhOS reset, but the Installed folder stays.\n"
        ),
    )
    for installer_name, contents in APPLE_INSTALLERS.items():
        replace_file(APPLE_DIR / installer_name, contents)
    replace_file(
        NEO_DIR / "Neo Readme.txt",
        (
            "Neo Web by LucienCO lives in this folder.\n"
            "Open Neo Web.installer to install the browser into B:\\Installed.\n"
            "Once installed, Neo Web can search with Bing and open pages in your default browser.\n"
        ),
    )
    for installer_name, contents in NEO_INSTALLERS.items():
        replace_file(NEO_DIR / installer_name, contents)
    ensure_demo_file(
        USER_DATA_DIR / "Welcome.txt",
        "Welcome to the BruhOS C: drive.\nFiles placed here in Windows also appear in BruhOS.\n",
    )


def paint_rect(image, x1, y1, x2, y2, color):
    image.put(color, to=(x1, y1, x2, y2))


def create_icon_assets(master):
    assets = {
        "folder": ICONS_DIR / "folder.png",
        "text_file": ICONS_DIR / "text_file.png",
        "word_file": ICONS_DIR / "word_file.png",
        "font_file": ICONS_DIR / "font_file.png",
        "powerpoint_file": ICONS_DIR / "powerpoint_file.png",
        "excel_file": ICONS_DIR / "excel_file.png",
        "terminal_file": ICONS_DIR / "terminal_file.png",
        "ios_app": ICONS_DIR / "ios_app.png",
        "videos_folder": ICONS_DIR / "videos_folder.png",
        "photos_folder": ICONS_DIR / "photos_folder.png",
        "notes_folder": ICONS_DIR / "notes_folder.png",
        "installer_file": ICONS_DIR / "installer_file.png",
        "itunes_app": ICONS_DIR / "itunes_app.png",
        "essentials_app": ICONS_DIR / "essentials_app.png",
        "keynote_app": ICONS_DIR / "keynote_app.png",
        "numbers_app": ICONS_DIR / "numbers_app.png",
        "pages_app": ICONS_DIR / "pages_app.png",
        "neo_installer": ICONS_DIR / "neo_installer.png",
        "neo_app": ICONS_DIR / "neo_app.png",
        "mac_file": ICONS_DIR / "mac_file.png",
        "windows_file": ICONS_DIR / "windows_file.png",
        "python_file": ICONS_DIR / "python_file.png",
        "bruh_app": ICONS_DIR / "bruh_app.png",
    }
    folder = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(folder, 0, 0, 128, 128, "#ffffff")
    paint_rect(folder, 0, 0, 64, 46, "#c99900")
    paint_rect(folder, 0, 46, 128, 128, "#fff200")
    folder.write(str(assets["folder"]), format="png")

    document = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(document, 0, 0, 128, 128, "#ffffff")
    paint_rect(document, 0, 0, 128, 126, "#f4f4f4")
    for x in range(0, 128):
        document.put("#6d6d6d", (x, 0))
        document.put("#6d6d6d", (x, 1))
        document.put("#6d6d6d", (x, 126))
        document.put("#6d6d6d", (x, 127))
    for y in range(0, 128):
        document.put("#6d6d6d", (0, y))
        document.put("#6d6d6d", (1, y))
    for step in range(0, 24):
        document.put("#6d6d6d", (80 + step, 104 + step))
        document.put("#6d6d6d", (81 + step, 104 + step))
        document.put("#6d6d6d", (104, 80 + step))
        document.put("#6d6d6d", (105, 80 + step))
    for fill_x in range(81, 105):
        for fill_y in range(81, 105):
            if fill_x + fill_y >= 185:
                document.put("#d9d9d9", (fill_x, fill_y))
    document.write(str(assets["text_file"]), format="png")

    word = tk.PhotoImage(master=master, width=128, height=128)
    word.tk.call(word, "copy", document)
    paint_rect(word, 0, 52, 44, 80, "#42c7f4")
    paint_rect(word, 0, 80, 44, 102, "#3b9dff")
    paint_rect(word, 0, 102, 44, 128, "#1d4ed8")
    word.write(str(assets["word_file"]), format="png")

    font_file = tk.PhotoImage(master=master, width=128, height=128)
    font_file.tk.call(font_file, "copy", document)
    paint_rect(font_file, 0, 70, 40, 128, "#f2f2f2")
    paint_rect(font_file, 8, 120, 34, 126, "#2f80ed")
    paint_rect(font_file, 12, 106, 30, 112, "#2f80ed")
    paint_rect(font_file, 16, 92, 26, 98, "#2f80ed")
    paint_rect(font_file, 18, 78, 24, 92, "#2f80ed")
    font_file.write(str(assets["font_file"]), format="png")

    powerpoint_file = tk.PhotoImage(master=master, width=128, height=128)
    powerpoint_file.tk.call(powerpoint_file, "copy", document)
    paint_rect(powerpoint_file, 0, 70, 46, 128, "#f44336")
    paint_rect(powerpoint_file, 16, 70, 48, 96, "#ff8a72")
    powerpoint_file.write(str(assets["powerpoint_file"]), format="png")

    excel_file = tk.PhotoImage(master=master, width=128, height=128)
    excel_file.tk.call(excel_file, "copy", document)
    paint_rect(excel_file, 0, 70, 46, 128, "#2e7d32")
    paint_rect(excel_file, 0, 70, 46, 96, "#5fd35f")
    for y in range(70, 96):
        excel_file.put("#efefef", (23, y))
    for x in range(0, 46):
        excel_file.put("#efefef", (x, 83))
    excel_file.write(str(assets["excel_file"]), format="png")

    def make_window_shell():
        base = tk.PhotoImage(master=master, width=128, height=128)
        paint_rect(base, 0, 0, 128, 128, "#f2f2f2")
        paint_rect(base, 0, 0, 34, 34, "#a7a7a7")
        paint_rect(base, 34, 0, 94, 34, "#1d4ed8")
        paint_rect(base, 94, 0, 128, 34, "#a7a7a7")
        for x in range(128):
            base.put("#6d6d6d", (x, 0))
            base.put("#6d6d6d", (x, 1))
            base.put("#6d6d6d", (x, 126))
            base.put("#6d6d6d", (x, 127))
        for y in range(128):
            base.put("#6d6d6d", (0, y))
            base.put("#6d6d6d", (1, y))
            base.put("#6d6d6d", (126, y))
            base.put("#6d6d6d", (127, y))
        return base

    terminal_file = make_window_shell()
    paint_rect(terminal_file, 0, 34, 128, 128, "#000000")
    paint_rect(terminal_file, 46, 72, 52, 78, "#ffffff")
    paint_rect(terminal_file, 52, 78, 58, 84, "#ffffff")
    paint_rect(terminal_file, 58, 84, 64, 90, "#ffffff")
    paint_rect(terminal_file, 70, 88, 96, 94, "#ffffff")
    terminal_file.write(str(assets["terminal_file"]), format="png")

    ios_app = make_window_shell()
    paint_rect(ios_app, 28, 54, 34, 96, "#000000")
    paint_rect(ios_app, 52, 54, 58, 96, "#000000")
    paint_rect(ios_app, 76, 54, 82, 96, "#000000")
    paint_rect(ios_app, 34, 54, 52, 60, "#000000")
    paint_rect(ios_app, 58, 90, 76, 96, "#000000")
    paint_rect(ios_app, 34, 72, 52, 78, "#000000")
    paint_rect(ios_app, 58, 54, 76, 60, "#000000")
    paint_rect(ios_app, 58, 72, 76, 78, "#000000")
    ios_app.write(str(assets["ios_app"]), format="png")

    mac_file = make_window_shell()
    paint_rect(mac_file, 32, 48, 86, 96, "#1d4ed8")
    paint_rect(mac_file, 54, 48, 58, 60, "#ffffff")
    paint_rect(mac_file, 68, 54, 74, 66, "#000000")
    paint_rect(mac_file, 44, 82, 76, 86, "#000000")
    paint_rect(mac_file, 42, 72, 48, 78, "#000000")
    paint_rect(mac_file, 76, 72, 82, 78, "#000000")
    paint_rect(mac_file, 80, 48, 88, 96, "#ffffff")
    mac_file.write(str(assets["mac_file"]), format="png")

    windows_file = make_window_shell()
    paint_rect(windows_file, 34, 48, 60, 74, "#1d4ed8")
    paint_rect(windows_file, 62, 48, 88, 74, "#1d4ed8")
    paint_rect(windows_file, 34, 76, 60, 102, "#1d4ed8")
    paint_rect(windows_file, 62, 76, 88, 102, "#1d4ed8")
    for y in range(48, 102):
        windows_file.put("#ffffff", (61, y))
    for x in range(34, 88):
        windows_file.put("#ffffff", (x, 75))
    windows_file.write(str(assets["windows_file"]), format="png")

    python_file = make_window_shell()
    paint_rect(python_file, 36, 56, 64, 92, "#1d4ed8")
    paint_rect(python_file, 62, 42, 90, 78, "#1d4ed8")
    paint_rect(python_file, 64, 70, 92, 106, "#fff200")
    paint_rect(python_file, 36, 70, 64, 98, "#1d4ed8")
    python_file.write(str(assets["python_file"]), format="png")

    bruh_app = make_window_shell()
    paint_rect(bruh_app, 24, 60, 104, 66, "#000000")
    paint_rect(bruh_app, 28, 52, 34, 88, "#000000")
    paint_rect(bruh_app, 36, 52, 42, 66, "#000000")
    paint_rect(bruh_app, 36, 74, 42, 88, "#000000")
    paint_rect(bruh_app, 48, 52, 54, 88, "#000000")
    paint_rect(bruh_app, 56, 82, 70, 88, "#000000")
    paint_rect(bruh_app, 72, 52, 78, 88, "#000000")
    paint_rect(bruh_app, 80, 52, 86, 88, "#000000")
    paint_rect(bruh_app, 88, 60, 104, 66, "#000000")
    bruh_app.write(str(assets["bruh_app"]), format="png")

    videos_folder = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(videos_folder, 0, 0, 128, 128, "#ffffff")
    paint_rect(videos_folder, 0, 0, 64, 46, "#3f7f20")
    paint_rect(videos_folder, 0, 46, 128, 128, "#1eff00")
    paint_rect(videos_folder, 22, 58, 106, 112, "#d9d9d9")
    paint_rect(videos_folder, 28, 64, 100, 106, "#1eff00")
    for x1, y1, x2, y2 in ((34, 72, 48, 86), (78, 72, 92, 86), (34, 90, 48, 104), (78, 90, 92, 104)):
        paint_rect(videos_folder, x1, y1, x2, y2, "#e8e8e8")
        for y in range(y1, y2):
            videos_folder.put("#6d6d6d", (x1, y))
            videos_folder.put("#6d6d6d", (x2 - 1, y))
        for x in range(x1, x2):
            videos_folder.put("#6d6d6d", (x, y1))
            videos_folder.put("#6d6d6d", (x, y2 - 1))
    videos_folder.write(str(assets["videos_folder"]), format="png")

    photos_folder = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(photos_folder, 0, 0, 128, 128, "#ffffff")
    paint_rect(photos_folder, 0, 0, 64, 46, "#3b1b7a")
    paint_rect(photos_folder, 0, 46, 128, 128, "#9d00ff")
    paint_rect(photos_folder, 24, 58, 104, 112, "#dadada")
    paint_rect(photos_folder, 32, 66, 96, 104, "#7a00d1")
    paint_rect(photos_folder, 38, 72, 58, 92, "#dcdcdc")
    paint_rect(photos_folder, 52, 80, 86, 104, "#dcdcdc")
    photos_folder.write(str(assets["photos_folder"]), format="png")

    notes_folder = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(notes_folder, 0, 0, 128, 128, "#ffffff")
    paint_rect(notes_folder, 0, 0, 64, 46, "#124f5f")
    paint_rect(notes_folder, 0, 46, 128, 128, "#4f83db")
    paint_rect(notes_folder, 52, 64, 58, 116, "#ffffff")
    paint_rect(notes_folder, 40, 78, 52, 84, "#ffffff")
    paint_rect(notes_folder, 58, 78, 70, 84, "#ffffff")
    paint_rect(notes_folder, 46, 64, 52, 72, "#ffffff")
    paint_rect(notes_folder, 58, 64, 64, 72, "#ffffff")
    paint_rect(notes_folder, 46, 92, 52, 116, "#ffffff")
    notes_folder.write(str(assets["notes_folder"]), format="png")

    installer_file = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(installer_file, 0, 0, 128, 128, "#ffffff")
    paint_rect(installer_file, 48, 0, 80, 128, "#aaaaaa")
    paint_rect(installer_file, 0, 48, 128, 80, "#aaaaaa")
    paint_rect(installer_file, 28, 28, 100, 100, "#aaaaaa")
    paint_rect(installer_file, 50, 50, 78, 78, "#ffffff")
    paint_rect(installer_file, 0, 82, 34, 116, "#1d4ed8")
    paint_rect(installer_file, 8, 90, 14, 108, "#000000")
    paint_rect(installer_file, 18, 88, 24, 94, "#ffffff")
    paint_rect(installer_file, 18, 100, 24, 106, "#000000")
    installer_file.write(str(assets["installer_file"]), format="png")

    itunes_app = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(itunes_app, 0, 0, 128, 128, "#ffffff")
    paint_rect(itunes_app, 0, 0, 64, 128, "#4f83db")
    paint_rect(itunes_app, 64, 0, 96, 32, "#4f83db")
    paint_rect(itunes_app, 96, 0, 128, 128, "#ff00ff")
    paint_rect(itunes_app, 32, 32, 96, 96, "#ffffff")
    itunes_app.write(str(assets["itunes_app"]), format="png")

    essentials_app = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(essentials_app, 0, 0, 128, 128, "#ffffff")
    paint_rect(essentials_app, 10, 10, 118, 118, "#0047d6")
    paint_rect(essentials_app, 34, 20, 94, 42, "#f2f2f2")
    paint_rect(essentials_app, 34, 58, 84, 108, "#f2f2f2")
    paint_rect(essentials_app, 46, 66, 52, 84, "#000000")
    paint_rect(essentials_app, 56, 64, 62, 70, "#ffffff")
    paint_rect(essentials_app, 56, 78, 62, 84, "#000000")
    essentials_app.write(str(assets["essentials_app"]), format="png")

    keynote_app = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(keynote_app, 0, 0, 128, 128, "#ffffff")
    paint_rect(keynote_app, 0, 0, 42, 42, "#5a8ae0")
    paint_rect(keynote_app, 42, 0, 84, 42, "#ffffff")
    paint_rect(keynote_app, 84, 0, 128, 42, "#5a8ae0")
    paint_rect(keynote_app, 0, 42, 128, 84, "#5a8ae0")
    paint_rect(keynote_app, 42, 84, 84, 128, "#5a8ae0")
    paint_rect(keynote_app, 0, 84, 42, 128, "#ffffff")
    paint_rect(keynote_app, 84, 84, 128, 128, "#ffffff")
    keynote_app.write(str(assets["keynote_app"]), format="png")

    numbers_app = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(numbers_app, 0, 0, 128, 128, "#ffffff")
    paint_rect(numbers_app, 42, 0, 84, 42, "#1eff00")
    paint_rect(numbers_app, 0, 42, 42, 84, "#1eff00")
    paint_rect(numbers_app, 42, 42, 84, 84, "#1eff00")
    paint_rect(numbers_app, 42, 84, 84, 126, "#1eff00")
    paint_rect(numbers_app, 84, 84, 126, 126, "#1eff00")
    paint_rect(numbers_app, 0, 84, 42, 126, "#1eff00")
    numbers_app.write(str(assets["numbers_app"]), format="png")

    pages_app = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(pages_app, 0, 0, 128, 128, "#ffffff")
    paint_rect(pages_app, 84, 0, 126, 42, "#ffa31a")
    paint_rect(pages_app, 42, 42, 84, 84, "#ffa31a")
    paint_rect(pages_app, 0, 84, 42, 126, "#ffa31a")
    pages_app.write(str(assets["pages_app"]), format="png")

    neo_installer = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(neo_installer, 0, 0, 128, 128, "#ffffff")
    paint_rect(neo_installer, 32, 0, 96, 32, "#aaaaaa")
    paint_rect(neo_installer, 0, 32, 128, 96, "#aaaaaa")
    paint_rect(neo_installer, 32, 96, 96, 128, "#aaaaaa")
    paint_rect(neo_installer, 44, 44, 84, 84, "#ffffff")
    paint_rect(neo_installer, 0, 96, 32, 128, "#ff9d0a")
    paint_rect(neo_installer, 32, 96, 64, 128, "#fff200")
    paint_rect(neo_installer, 0, 64, 32, 96, "#ff9d0a")
    paint_rect(neo_installer, 32, 64, 64, 96, "#15ff00")
    neo_installer.write(str(assets["neo_installer"]), format="png")

    neo_app = tk.PhotoImage(master=master, width=128, height=128)
    paint_rect(neo_app, 0, 0, 128, 128, "#ffffff")
    block = 32
    paint_rect(neo_app, 32, 0, 96, 32, "#ff9d0a")
    paint_rect(neo_app, 0, 32, 64, 64, "#ff9d0a")
    paint_rect(neo_app, 0, 64, 32, 96, "#ff9d0a")
    paint_rect(neo_app, 64, 32, 128, 128, "#15ff00")
    neo_app.write(str(assets["neo_app"]), format="png")

    return assets


def is_bruh_app(path):
    if path.suffix.lower() != ".py" or not path.exists():
        return False
    try:
        source = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return False

    for line in source.splitlines():
        stripped = line.strip().replace(" ", "")
        if stripped.startswith("bruh=1"):
            return True
    return False


def get_bruh_app_name(path):
    try:
        source = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return path.stem

    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("app_name"):
            parts = stripped.split("=", 1)
            if len(parts) == 2:
                return parts[1].strip().strip("\"'")
    return path.stem


def get_pages_recent_paths():
    if not PAGES_RECENTS_FILE.exists():
        return []
    paths = []
    for line in PAGES_RECENTS_FILE.read_text(encoding="utf-8", errors="ignore").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        candidate = Path(stripped)
        if candidate.exists():
            paths.append(candidate)
    return paths


def add_pages_recent_path(path):
    path = Path(path)
    existing = [item for item in get_pages_recent_paths() if item != path]
    updated = [path] + existing[:14]
    PAGES_RECENTS_FILE.write_text("\n".join(str(item) for item in updated) + ("\n" if updated else ""), encoding="utf-8")


def pages_installed():
    pages_file = INSTALLED_DIR / "Pages.py"
    return pages_file.exists() and is_bruh_app(pages_file)


def get_numbers_recent_paths():
    if not NUMBERS_RECENTS_FILE.exists():
        return []
    paths = []
    for line in NUMBERS_RECENTS_FILE.read_text(encoding="utf-8", errors="ignore").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        candidate = Path(stripped)
        if candidate.exists():
            paths.append(candidate)
    return paths


def add_numbers_recent_path(path):
    path = Path(path)
    existing = [item for item in get_numbers_recent_paths() if item != path]
    updated = [path] + existing[:14]
    NUMBERS_RECENTS_FILE.write_text("\n".join(str(item) for item in updated) + ("\n" if updated else ""), encoding="utf-8")


def numbers_installed():
    numbers_file = INSTALLED_DIR / "Numbers.py"
    return numbers_file.exists() and is_bruh_app(numbers_file)


def read_text_lines(path):
    file_path = Path(path)
    if not file_path.exists():
        return []
    try:
        return [line.strip() for line in file_path.read_text(encoding="utf-8", errors="ignore").splitlines() if line.strip()]
    except OSError:
        return []


def write_text_lines(path, items):
    Path(path).write_text("\n".join(items) + ("\n" if items else ""), encoding="utf-8")


def get_neo_recent_tabs():
    return read_text_lines(NEO_RECENTS_FILE)


def add_neo_recent_tab(url):
    clean = url.strip()
    if not clean:
        return
    updated = [clean] + [item for item in get_neo_recent_tabs() if item != clean]
    write_text_lines(NEO_RECENTS_FILE, updated[:10])


def get_neo_favorites():
    return read_text_lines(NEO_FAVORITES_FILE)


def set_neo_favorites(urls):
    unique = []
    for url in urls:
        clean = url.strip()
        if clean and clean not in unique:
            unique.append(clean)
    write_text_lines(NEO_FAVORITES_FILE, unique[:20])


def format_bruhos_path(path):
    path = Path(path)
    if path == A_DRIVE:
        return "A:\\"
    if path == B_DRIVE:
        return "B:\\"
    if path == C_DRIVE:
        return "C:\\"
    if A_DRIVE in path.parents:
        relative = path.relative_to(A_DRIVE)
        return "A:\\" + str(relative).replace("/", "\\")
    if B_DRIVE in path.parents:
        relative = path.relative_to(B_DRIVE)
        return "B:\\" + str(relative).replace("/", "\\")
    if C_DRIVE in path.parents:
        relative = path.relative_to(C_DRIVE)
        return "C:\\" + str(relative).replace("/", "\\")
    return str(path)


class RetroButton(tk.Canvas):
    def __init__(self, master, width=72, height=36, command=None, draw=None, bg="#a6a6a6"):
        super().__init__(
            master,
            width=width,
            height=height,
            bg=bg,
            highlightthickness=0,
            bd=0,
            relief="flat",
            cursor="hand2",
        )
        self.command = command
        self.draw_fn = draw
        self.default_bg = bg
        self.bind("<Button-1>", self.on_click)
        self.bind("<Enter>", lambda event: self.configure(bg="#b8b8b8"))
        self.bind("<Leave>", lambda event: self.configure(bg=self.default_bg))
        self.redraw()

    def redraw(self):
        self.delete("all")
        w = int(self["width"])
        h = int(self["height"])
        self.create_rectangle(1, 1, w - 1, h - 1, fill=self["bg"], outline="#6d6d6d", width=2)
        if self.draw_fn:
            self.draw_fn(self, w, h)

    def on_click(self, _event):
        if callable(self.command):
            self.command()
        self.redraw()


class InternalWindow(tk.Frame):
    def __init__(self, shell, title, width=540, height=380, bg="#f4f4f4", x=80, y=80, app_name=None):
        super().__init__(shell.desktop, bg="#d4d4d4", highlightthickness=2, highlightbackground="#f1f1f1")
        self.shell = shell
        self.title = title
        self.app_name = app_name or title
        self.minimized = False
        self.layout_key = "center"
        self.default_size = {"width": width, "height": height}
        self.place(x=0, y=0, width=width, height=height)

        self.on_close_callback = None
        self.on_close_request = None
        self.context_actions = []

        top_row = tk.Frame(self, bg="#d4d4d4", height=50)
        top_row.pack(fill="x")

        left_button_box = tk.Frame(top_row, bg="#a8a8a8", width=116)
        left_button_box.pack(side="left", fill="y")
        left_button_box.pack_propagate(False)
        left_button_box.columnconfigure(0, weight=1)
        left_button_box.columnconfigure(1, weight=1)

        title_bar = tk.Frame(top_row, bg="#1400ff", height=50)
        title_bar.pack(side="left", fill="both", expand=True)

        right_button_box = tk.Frame(top_row, bg="#a8a8a8", width=116)
        right_button_box.pack(side="right", fill="y")
        right_button_box.pack_propagate(False)
        right_button_box.columnconfigure(0, weight=1)
        right_button_box.columnconfigure(1, weight=1)

        close_btn = RetroButton(left_button_box, width=58, height=50, command=self.close, draw=self.draw_close_icon)
        close_btn.grid(row=0, column=0, sticky="nsew")

        context_btn = RetroButton(
            left_button_box,
            width=58,
            height=50,
            command=self.show_context_menu,
            draw=self.draw_context_icon,
        )
        context_btn.grid(row=0, column=1, sticky="nsew")

        resize_btn = RetroButton(
            right_button_box,
            width=58,
            height=50,
            command=self.show_resize_menu,
            draw=self.draw_resize_icon,
        )
        resize_btn.grid(row=0, column=0, sticky="nsew")

        minimize_btn = RetroButton(
            right_button_box,
            width=58,
            height=50,
            command=self.minimize,
            draw=self.draw_minimize_icon,
        )
        minimize_btn.grid(row=0, column=1, sticky="nsew")

        self.title_label = tk.Label(
            title_bar,
            text=title,
            bg="#1400ff",
            fg="white",
            font=("Terminal", 16, "bold"),
        )
        self.title_label.place(relx=0.5, rely=0.5, anchor="center")

        divider = tk.Frame(self, bg="#7f7f7f", height=2)
        divider.pack(fill="x")

        self.content = tk.Frame(self, bg=bg)
        self.content.pack(fill="both", expand=True)

        self.bind("<Button-1>", lambda event: self.tkraise())
        self.content.bind("<Button-1>", lambda event: self.tkraise())
        self.tkraise()

    def draw_close_icon(self, canvas, w, h):
        pad_x = w * 0.22
        pad_y = h * 0.18
        canvas.create_line(pad_x, pad_y, w - pad_x, h - pad_y, fill="white", width=8)
        canvas.create_line(w - pad_x, pad_y, pad_x, h - pad_y, fill="white", width=8)

    def draw_minimize_icon(self, canvas, w, h):
        canvas.create_rectangle(w * 0.18, h * 0.4, w * 0.82, h * 0.62, fill="#efefef", outline="#6d6d6d", width=2)

    def draw_context_icon(self, canvas, w, h):
        points = [
            w * 0.2, h * 0.3,
            w * 0.5, h * 0.72,
            w * 0.8, h * 0.3,
        ]
        canvas.create_polygon(points, fill="#efefef", outline="#6d6d6d", width=2)

    def draw_resize_icon(self, canvas, w, h):
        canvas.create_rectangle(w * 0.22, h * 0.18, w * 0.78, h * 0.82, fill="#efefef", outline="#6d6d6d", width=2)

    def show_context_menu(self):
        menu = tk.Menu(self, tearoff=0, font=("Terminal", 10))
        actions = self.shell.get_window_context_actions(self)
        self.populate_menu(menu, actions)
        menu.tk_popup(self.winfo_rootx() + 58, self.winfo_rooty() + 50)

    def show_resize_menu(self):
        menu = tk.Menu(self, tearoff=0, font=("Terminal", 10))
        self.populate_menu(menu, self.get_resize_menu_items())
        menu.tk_popup(self.winfo_rootx() + self.winfo_width() - 116, self.winfo_rooty() + 50)

    def get_resize_menu_items(self):
        return [
            ("Full / Center", lambda: self.shell.apply_window_layout(self, "center")),
            ("Half / Left", lambda: self.shell.apply_window_layout(self, "left")),
            ("Half / Right", lambda: self.shell.apply_window_layout(self, "right")),
            ("Quarter / Top Left", lambda: self.shell.apply_window_layout(self, "top_left")),
            ("Quarter / Top Right", lambda: self.shell.apply_window_layout(self, "top_right")),
            ("Quarter / Bottom Left", lambda: self.shell.apply_window_layout(self, "bottom_left")),
            ("Quarter / Bottom Right", lambda: self.shell.apply_window_layout(self, "bottom_right")),
        ]

    def populate_menu(self, menu, items):
        for label, action in items:
            if isinstance(action, list):
                submenu = tk.Menu(menu, tearoff=0, font=("Terminal", 10))
                self.populate_menu(submenu, action)
                menu.add_cascade(label=label, menu=submenu)
            else:
                menu.add_command(label=label, command=action)

    def minimize(self):
        if self.minimized:
            return
        self.minimized = True
        self.place_forget()
        self.shell.refresh_taskbar_buttons()

    def restore(self):
        if not self.minimized:
            self.tkraise()
            return
        self.minimized = False
        self.shell.apply_window_layout(self, self.layout_key)
        self.tkraise()
        self.shell.refresh_taskbar_buttons()

    def close(self):
        if callable(self.on_close_request):
            should_close = self.on_close_request()
            if should_close is False:
                return
        if callable(self.on_close_callback):
            self.on_close_callback()
        if self in self.shell.windows:
            self.shell.windows.remove(self)
        self.destroy()
        self.shell.refresh_taskbar_buttons()


class FileManagerWindow:
    def __init__(self, shell):
        self.shell = shell
        self.window = shell.create_window("File Manager", width=860, height=540, bg="#efefef", x=42, y=32)
        self.window.on_close_request = self.confirm_shutdown
        self.selection = USER_DATA_DIR
        self.history = [self.selection]
        self.history_index = 0
        self.expanded = {A_DRIVE, B_DRIVE, C_DRIVE}
        self.tree_rows = {}
        self.left_body = None
        self.left_canvas = None
        self.left_window_id = None
        self.right_canvas = None
        self.right_window_id = None
        self.current_title = None
        self.icon_area = None
        self.status_var = tk.StringVar(value="")
        self.path_var = tk.StringVar(value="")

        self.build_ui()
        self.refresh_tree()
        self.select_path(self.selection, push_history=False)

    def confirm_shutdown(self):
        return self.shell.confirm_shutdown()

    def build_ui(self):
        root = self.window.content
        root.columnconfigure(0, weight=0)
        root.columnconfigure(1, weight=1)
        root.rowconfigure(1, weight=1)

        left = tk.Frame(root, bg="#d9d9d9", width=260)
        left.grid(row=0, column=0, rowspan=2, sticky="nsew")
        left.grid_propagate(False)

        right_toolbar = tk.Frame(root, bg="#d0d0d0", height=84)
        right_toolbar.grid(row=0, column=1, sticky="nsew")
        right_toolbar.grid_propagate(False)

        right_main = tk.Frame(root, bg="white")
        right_main.grid(row=1, column=1, sticky="nsew")
        right_main.rowconfigure(0, weight=1)
        right_main.columnconfigure(0, weight=1)

        self.left_canvas = tk.Canvas(left, bg="#d9d9d9", highlightthickness=0)
        left_scroll = tk.Scrollbar(left, orient="vertical", command=self.left_canvas.yview)
        self.left_body = tk.Frame(self.left_canvas, bg="#d9d9d9")
        self.left_body.bind(
            "<Configure>",
            lambda event: self.left_canvas.configure(scrollregion=self.left_canvas.bbox("all")),
        )
        self.left_window_id = self.left_canvas.create_window((0, 0), anchor="nw", window=self.left_body)
        self.left_canvas.bind("<Configure>", self.resize_tree_canvas)
        self.left_canvas.configure(yscrollcommand=left_scroll.set)
        self.left_canvas.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=8)
        left_scroll.pack(side="right", fill="y", pady=8)

        back_btn = RetroButton(right_toolbar, width=110, height=84, command=self.go_back, draw=self.draw_back_icon)
        back_btn.pack(side="left")

        self.current_title = tk.Label(
            right_toolbar,
            text="",
            bg="#1400ff",
            fg="white",
            font=("Terminal", 24, "bold"),
        )
        self.current_title.pack(side="left", fill="both", expand=True)

        add_btn = RetroButton(right_toolbar, width=110, height=84, command=self.prompt_new_item, draw=self.draw_plus_icon)
        add_btn.pack(side="right")

        browser_frame = tk.Frame(right_main, bg="white")
        browser_frame.grid(row=0, column=0, sticky="nsew")
        browser_frame.rowconfigure(0, weight=1)
        browser_frame.columnconfigure(0, weight=1)

        self.right_canvas = tk.Canvas(browser_frame, bg="white", highlightthickness=0)
        right_scroll = tk.Scrollbar(browser_frame, orient="vertical", command=self.right_canvas.yview)
        self.icon_area = tk.Frame(self.right_canvas, bg="white")
        self.icon_area.bind(
            "<Configure>",
            lambda event: self.right_canvas.configure(scrollregion=self.right_canvas.bbox("all")),
        )
        self.right_window_id = self.right_canvas.create_window((0, 0), anchor="nw", window=self.icon_area)
        self.right_canvas.bind("<Configure>", self.resize_file_canvas)
        self.right_canvas.configure(yscrollcommand=right_scroll.set)
        self.right_canvas.grid(row=0, column=0, sticky="nsew")
        right_scroll.grid(row=0, column=1, sticky="ns")

        path_bar = tk.Label(
            right_main,
            textvariable=self.path_var,
            anchor="w",
            bg="#e6e6e6",
            fg="black",
            font=("Terminal", 11),
            padx=10,
            pady=6,
        )
        path_bar.grid(row=1, column=0, sticky="ew")

        status_bar = tk.Label(
            right_main,
            textvariable=self.status_var,
            anchor="w",
            bg="#f0f0f0",
            fg="black",
            font=("Terminal", 12),
            padx=10,
            pady=6,
        )
        status_bar.grid(row=2, column=0, sticky="ew")

    def resize_tree_canvas(self, event):
        if self.left_window_id is not None:
            self.left_canvas.itemconfigure(self.left_window_id, width=event.width)

    def resize_file_canvas(self, event):
        if self.right_window_id is not None:
            self.right_canvas.itemconfigure(self.right_window_id, width=event.width)

    def on_mousewheel(self, event, canvas):
        delta = 0
        if hasattr(event, "delta") and event.delta:
            delta = -1 * int(event.delta / 120)
        elif getattr(event, "num", None) == 4:
            delta = -1
        elif getattr(event, "num", None) == 5:
            delta = 1
        if delta:
            canvas.yview_scroll(delta, "units")

    def bind_scroll_target(self, widget, canvas):
        widget.bind("<MouseWheel>", lambda event, c=canvas: self.on_mousewheel(event, c))
        widget.bind("<Button-4>", lambda event, c=canvas: self.on_mousewheel(event, c))
        widget.bind("<Button-5>", lambda event, c=canvas: self.on_mousewheel(event, c))
        for child in widget.winfo_children():
            self.bind_scroll_target(child, canvas)

    def draw_back_icon(self, canvas, w, h):
        points = [
            w * 0.18, h * 0.5,
            w * 0.52, h * 0.2,
            w * 0.52, h * 0.38,
            w * 0.82, h * 0.38,
            w * 0.82, h * 0.62,
            w * 0.52, h * 0.62,
            w * 0.52, h * 0.8,
        ]
        canvas.create_polygon(points, fill="#f4f4f4", outline="#6d6d6d", width=2)

    def draw_plus_icon(self, canvas, w, h):
        canvas.create_rectangle(w * 0.42, h * 0.18, w * 0.58, h * 0.82, fill="#f4f4f4", outline="#6d6d6d", width=2)
        canvas.create_rectangle(w * 0.18, h * 0.42, w * 0.82, h * 0.58, fill="#f4f4f4", outline="#6d6d6d", width=2)

    def get_display_name(self, path):
        if path == A_DRIVE:
            return "A:"
        if path == B_DRIVE:
            return "B:"
        if path == C_DRIVE:
            return "C:"
        return path.name

    def iter_tree(self):
        for drive in (A_DRIVE, B_DRIVE, C_DRIVE):
            yield drive, 0
            if drive in self.expanded:
                yield from self.iter_children(drive, 1)

    def iter_children(self, parent, depth):
        try:
            children = sorted([child for child in parent.iterdir() if child.is_dir()], key=lambda p: p.name.lower())
        except FileNotFoundError:
            return
        for child in children:
            yield child, depth
            if child in self.expanded:
                yield from self.iter_children(child, depth + 1)

    def refresh_tree(self):
        for widget in self.left_body.winfo_children():
            widget.destroy()
        self.tree_rows.clear()

        for path, depth in self.iter_tree():
            row = tk.Frame(self.left_body, bg="#ececec", height=54, highlightthickness=2, highlightbackground="#f8f8f8")
            row.pack(fill="x", pady=1)
            row.pack_propagate(False)

            inner = tk.Frame(row, bg="#ececec")
            inner.pack(fill="both", expand=True, padx=6)

            spacer = tk.Frame(inner, bg="#ececec", width=18 * depth)
            spacer.pack(side="left")

            has_child_dirs = path.is_dir() and any(child.is_dir() for child in path.iterdir())
            button_text = "-" if path in self.expanded else "+"
            if not has_child_dirs:
                button_text = " "

            toggle = tk.Button(
                inner,
                text=button_text,
                width=2,
                command=lambda p=path: self.toggle_path(p),
                bg="#000000",
                fg="white",
                relief="flat",
                font=("Terminal", 16, "bold"),
                activebackground="#111111",
            )
            toggle.pack(side="left", padx=(0, 8), pady=6)

            label = tk.Label(
                inner,
                text=self.get_display_name(path),
                bg="#ececec",
                fg="black",
                anchor="w",
                font=("Terminal", 18),
            )
            label.pack(side="left", fill="x", expand=True)
            for widget in (row, inner, label):
                widget.bind("<Button-1>", lambda event, p=path: self.select_path(p))

            self.tree_rows[path] = row

        self.highlight_selection()
        self.bind_scroll_target(self.left_body, self.left_canvas)

    def highlight_selection(self):
        for path, row in self.tree_rows.items():
            active = path == self.selection
            color = "#1200ff" if active else "#ececec"
            text = "white" if active else "black"
            for widget in row.winfo_children():
                widget.configure(bg=color)
                for child in widget.winfo_children():
                    if isinstance(child, tk.Label):
                        child.configure(bg=color, fg=text)
                    elif isinstance(child, tk.Frame):
                        child.configure(bg=color)

    def toggle_path(self, path):
        if not path.is_dir():
            return
        child_dirs = [child for child in path.iterdir() if child.is_dir()]
        if not child_dirs:
            self.select_path(path)
            return
        if path in self.expanded:
            self.expanded.remove(path)
        else:
            self.expanded.add(path)
        self.refresh_tree()

    def push_history(self, path):
        self.history = self.history[: self.history_index + 1]
        self.history.append(path)
        self.history_index = len(self.history) - 1

    def ensure_parents_expanded(self, path):
        for parent in path.parents:
            if parent in {A_DRIVE, B_DRIVE, C_DRIVE} or parent in self.expanded:
                self.expanded.add(parent)
            if parent == DRIVES_DIR:
                break

    def select_path(self, path, push_history=True):
        self.selection = path
        self.ensure_parents_expanded(path)
        if push_history:
            self.push_history(path)
        self.refresh_tree()
        self.refresh_right_pane()

    def go_back(self):
        if self.history_index > 0:
            self.history_index -= 1
            self.selection = self.history[self.history_index]
            self.refresh_tree()
            self.refresh_right_pane()
            return
        if self.selection.parent != self.selection and self.selection not in {A_DRIVE, B_DRIVE, C_DRIVE}:
            self.select_path(self.selection.parent)

    def prompt_new_item(self):
        if not self.selection.is_dir():
            return
        choice = simpledialog.askstring("New Item", "Create 'folder' or 'text'?")
        if not choice:
            return
        choice = choice.strip().lower()
        if choice == "folder":
            name = simpledialog.askstring("New Folder", "Folder name:")
            if not name:
                return
            (self.selection / name).mkdir(parents=True, exist_ok=True)
        elif choice == "text":
            name = simpledialog.askstring("New Text Document", "File name:")
            if not name:
                return
            target = self.selection / (name if name.endswith(".txt") else f"{name}.txt")
            ensure_demo_file(target, "")
        else:
            messagebox.showinfo("File Manager", "Type 'folder' or 'text'.")
            return
        self.refresh_tree()
        self.refresh_right_pane()

    def open_item(self, path):
        if path.is_dir():
            self.select_path(path)
            return
        if path.suffix.lower() == ".installer":
            self.shell.run_installer(path, on_complete=self.refresh_after_install)
            return
        if path.suffix.lower() == ".docx" and pages_installed():
            self.shell.open_pages_editor(filepath=path)
            return
        if path.suffix.lower() == ".xlsx" and numbers_installed():
            self.shell.open_numbers_editor(filepath=path)
            return
        if path.suffix.lower() == ".sh":
            self.shell.open_terminal(script_path=path)
            return
        if path.suffix.lower() == ".py" and is_bruh_app(path):
            self.shell.launch_bruh_app(path)
            return
        if path.suffix.lower() in {".txt", ".md", ".py", ".json", ".ini", ".log"}:
            self.shell.open_text_editor(filepath=path)
            return
        messagebox.showinfo("File Manager", f"BruhOS can see this file, but it has no viewer yet:\n{path}")

    def refresh_after_install(self):
        self.refresh_tree()
        self.refresh_right_pane()

    def import_to_current_folder(self):
        source = filedialog.askopenfilename(title="Import file into BruhOS")
        if not source:
            return
        src = Path(source)
        dest = self.selection / src.name
        dest.write_bytes(src.read_bytes())
        self.refresh_right_pane()

    def refresh_right_pane(self):
        for widget in self.icon_area.winfo_children():
            widget.destroy()

        self.current_title.config(text=self.get_display_name(self.selection))
        self.path_var.set(self.format_path(self.selection))
        if not self.selection.exists():
            self.status_var.set("Missing folder.")
            return

        entries = sorted(self.selection.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
        self.status_var.set(f"{len(entries)} item(s) in {self.selection}")

        toolbar = tk.Frame(self.icon_area, bg="white")
        toolbar.pack(fill="x", padx=18, pady=(18, 0))
        tk.Button(toolbar, text="Import File", command=self.import_to_current_folder, bg="#d8d8d8", font=("Terminal", 12)).pack(
            side="right"
        )

        grid = tk.Frame(self.icon_area, bg="white")
        grid.pack(fill="both", expand=True, padx=18, pady=18)

        for index, entry in enumerate(entries):
            row = index // 3
            col = index % 3
            card = tk.Frame(grid, bg="white", width=220, height=180)
            card.grid(row=row, column=col, padx=22, pady=12, sticky="nw")
            card.grid_propagate(False)

            icon = tk.Canvas(card, width=110, height=92, bg="white", highlightthickness=0)
            icon.pack(pady=(4, 6))
            self.draw_item_icon(icon, entry)

            label = tk.Label(
                card,
                text=self.wrap_name(entry.name),
                bg="white",
                fg="black",
                font=("Terminal", 17),
                justify="center",
            )
            label.pack()

            for widget in (card, icon, label):
                widget.bind("<Double-Button-1>", lambda event, p=entry: self.open_item(p))
                widget.bind("<Button-1>", lambda event, p=entry: self.status_var.set(str(p)))

        self.bind_scroll_target(self.icon_area, self.right_canvas)

    def wrap_name(self, name, width=14):
        lines = []
        remaining = name
        while len(remaining) > width:
            lines.append(remaining[:width])
            remaining = remaining[width:]
        if remaining:
            lines.append(remaining)
        return "\n".join(lines)

    def draw_item_icon(self, canvas, path):
        stem = path.stem.lower()
        suffix = path.suffix.lower()
        if path.is_dir() and path.name.lower() == "videos":
            icon = self.shell.get_file_icon("videos_folder", size="small")
        elif path.is_dir() and path.name.lower() == "photos":
            icon = self.shell.get_file_icon("photos_folder", size="small")
        elif path.is_dir() and path.name.lower() == "notes":
            icon = self.shell.get_file_icon("notes_folder", size="small")
        elif path.is_dir():
            icon = self.shell.get_file_icon("folder", size="small")
        elif path.name.lower() == "neo web.installer":
            icon = self.shell.get_file_icon("neo_installer", size="small")
        elif suffix == ".installer":
            icon = self.shell.get_file_icon("installer_file", size="small")
        elif stem == "itunes":
            icon = self.shell.get_file_icon("itunes_app", size="small")
        elif stem == "essentials":
            icon = self.shell.get_file_icon("essentials_app", size="small")
        elif stem == "keynote":
            icon = self.shell.get_file_icon("keynote_app", size="small")
        elif stem == "numbers":
            icon = self.shell.get_file_icon("numbers_app", size="small")
        elif stem == "pages":
            icon = self.shell.get_file_icon("pages_app", size="small")
        elif stem == "neo web":
            icon = self.shell.get_file_icon("neo_app", size="small")
        elif stem == "terminal":
            icon = self.shell.get_file_icon("terminal_file", size="small")
        elif suffix == ".sh":
            icon = self.shell.get_file_icon("terminal_file", size="small")
        elif suffix == ".ipa":
            icon = self.shell.get_file_icon("ios_app", size="small")
        elif suffix in {".ttf", ".otf"}:
            icon = self.shell.get_file_icon("font_file", size="small")
        elif suffix == ".pptx":
            icon = self.shell.get_file_icon("powerpoint_file", size="small")
        elif suffix == ".xlsx":
            icon = self.shell.get_file_icon("excel_file", size="small")
        elif suffix in {".app", ".dmg"}:
            icon = self.shell.get_file_icon("mac_file", size="small")
        elif suffix in {".exe", ".msi", ".lnk"}:
            icon = self.shell.get_file_icon("windows_file", size="small")
        elif suffix == ".py" and is_bruh_app(path):
            icon = self.shell.get_file_icon("bruh_app", size="small")
        elif suffix == ".py":
            icon = self.shell.get_file_icon("python_file", size="small")
        elif suffix == ".docx":
            icon = self.shell.get_file_icon("word_file", size="small")
        else:
            icon = self.shell.get_file_icon("text_file", size="small")
        canvas.image = icon
        canvas.create_image(55, 46, image=icon)

    def format_path(self, path):
        return format_bruhos_path(path)


class VirtualOS:
    def __init__(self):
        self.needs_setup = not (SETUP_DIR / "setup.ini").exists()
        if self.needs_setup:
            reset_user_drives()
        setup_vm_drives()
        self.root = tk.Tk()
        self.root.title("BruhOS Virtual Machine")
        self.root.geometry("1280x820")
        self.root.minsize(1100, 720)
        self.root.configure(bg="#005ba6")

        self.windows = []
        self.clock_label = None
        self.task_button_strip = None
        self.taskbar_left_button = None
        self.taskbar_right_button = None
        self.taskbar = None
        self.setup_overlay = None
        self.startup_overlay = None
        self.file_manager_window = None
        self.next_layout_index = 0
        self.taskbar_offset = 0
        self.icon_assets = create_icon_assets(self.root)
        self.icon_cache = {}
        self.desktop_icon_frames = []

        self.desktop_host = tk.Frame(self.root, bg="#005ba6")
        self.desktop_host.pack(fill="both", expand=True)
        self.desktop_canvas = tk.Canvas(self.desktop_host, bg="#005ba6", highlightthickness=0)
        self.desktop_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.desktop_canvas.bind("<Configure>", self.paint_desktop)

        self.desktop = tk.Frame(self.desktop_host, bg="#005ba6")
        self.desktop.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.build_desktop_icons()
        self.build_taskbar()
        self.tick_clock()
        self.show_startup_screen()

    def get_file_icon(self, kind, size="small"):
        key = (kind, size)
        if key not in self.icon_cache:
            path = self.icon_assets[kind]
            image = tk.PhotoImage(file=str(path))
            if size == "small":
                image = image.subsample(2, 2)
            self.icon_cache[key] = image
        return self.icon_cache[key]

    def paint_desktop(self, event=None):
        self.desktop_canvas.delete("bg")
        width = self.desktop_canvas.winfo_width() or self.root.winfo_width()
        height = self.desktop_canvas.winfo_height() or self.root.winfo_height()
        self.desktop_canvas.create_rectangle(0, 0, width, height, fill="#0066b3", outline="", tags="bg")
        self.desktop_canvas.create_rectangle(0, 0, width, height, outline="#2c8fe0", width=6, tags="bg")
        for i in range(0, width, 120):
            self.desktop_canvas.create_line(i, 0, i + 160, height, fill="#0a75c7", width=4, tags="bg")

    def build_taskbar(self):
        taskbar = tk.Frame(self.root, bg="#a5a5a5", height=54, highlightthickness=2, highlightbackground="#d8d8d8")
        self.taskbar = taskbar

        self.taskbar_left_button = tk.Button(
            taskbar,
            text="<",
            command=lambda: self.scroll_taskbar(-1),
            bg="#d8d8d8",
            relief="raised",
            font=("Terminal", 14, "bold"),
            width=3,
        )
        self.taskbar_left_button.pack(side="left", padx=(6, 4), pady=6)

        self.task_button_strip = tk.Frame(taskbar, bg="#a5a5a5")
        self.task_button_strip.pack(side="left", fill="x", expand=True, padx=4)

        self.taskbar_right_button = tk.Button(
            taskbar,
            text=">",
            command=lambda: self.scroll_taskbar(1),
            bg="#d8d8d8",
            relief="raised",
            font=("Terminal", 14, "bold"),
            width=3,
        )
        self.taskbar_right_button.pack(side="right", padx=(4, 6), pady=6)

        self.clock_label = tk.Label(taskbar, text="", bg="#a5a5a5", fg="black", font=("Terminal", 13, "bold"))
        self.clock_label.pack(side="right", padx=8)

    def show_startup_screen(self):
        self.startup_overlay = tk.Frame(self.root, bg="black")
        self.startup_overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

        logo = tk.Label(self.startup_overlay, text="bruhOS", bg="black", fg="white", font=("Segoe UI", 72))
        logo.place(relx=0.5, rely=0.5, anchor="center")

        bar_canvas = tk.Canvas(self.startup_overlay, width=900, height=48, bg="black", highlightthickness=0)
        bar_canvas.place(relx=0.5, rely=1.0, anchor="s", y=-92)
        bar_canvas.create_rectangle(0, 0, 900, 48, fill="#111111", outline="#111111")
        segments = [
            ("#ff1a12", 0, 0.25),
            ("#1eff00", 0.25, 0.5),
            ("#4f83db", 0.5, 0.78),
            ("#fff200", 0.78, 1.0),
        ]
        segment_ids = []
        for color, start_ratio, end_ratio in segments:
            segment_ids.append(
                bar_canvas.create_rectangle(
                    900 * start_ratio,
                    0,
                    900 * start_ratio,
                    48,
                    fill=color,
                    outline=color,
                )
            )

        footer = tk.Frame(self.startup_overlay, bg="black")
        footer.place(relx=0.5, rely=1.0, anchor="s", y=-28)

        link = tk.Label(footer, text=GITHUB_URL, bg="black", fg="white", cursor="hand2", font=("Terminal", 16, "underline"))
        link.pack(side="left")
        tk.Label(footer, text=" | Made with OpenAI Codex", bg="black", fg="white", font=("Terminal", 16)).pack(side="left")
        link.bind("<Button-1>", lambda event: webbrowser.open(GITHUB_URL))

        progress_points = [0.03, 0.09, 0.12, 0.18, 0.19, 0.27, 0.35, 0.36, 0.44, 0.52, 0.53, 0.64, 0.71, 0.72, 0.86, 0.9, 0.91, 1.0]
        progress_delays = [90, 140, 60, 170, 45, 110, 150, 55, 120, 180, 50, 140, 160, 45, 120, 80, 45, 120]
        animation = {"index": 0}

        def animate():
            progress_ratio = progress_points[animation["index"]]
            for segment_id, (_, start_ratio, end_ratio) in zip(segment_ids, segments):
                start_x = 900 * start_ratio
                end_x = 900 * end_ratio
                segment_width = end_x - start_x
                fill_ratio = min(1.0, max(0.0, (progress_ratio - start_ratio) / max(0.001, end_ratio - start_ratio)))
                bar_canvas.coords(segment_id, start_x, 0, start_x + segment_width * fill_ratio, 48)
            animation["index"] += 1
            if animation["index"] < len(progress_points):
                self.root.after(progress_delays[animation["index"] - 1], animate)
                return
            self.close_startup_screen()

        animate()

    def close_startup_screen(self):
        if self.startup_overlay is not None and self.startup_overlay.winfo_exists():
            self.startup_overlay.destroy()
        self.startup_overlay = None
        self.reveal_shell_elements()

    def show_setup_screen(self):
        self.setup_overlay = tk.Frame(self.root, bg="#005ba6")
        self.setup_overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

        panel = tk.Frame(
            self.setup_overlay,
            bg="#d9d9d9",
            highlightthickness=3,
            highlightbackground="#f0f0f0",
        )
        panel.place(relx=0.5, rely=0.5, anchor="center", width=760, height=500)

        title_bar = tk.Frame(panel, bg="#1400ff", height=72)
        title_bar.pack(fill="x")
        tk.Label(title_bar, text="BruhOS Setup", bg="#1400ff", fg="white", font=("Terminal", 26, "bold")).place(
            relx=0.5,
            rely=0.5,
            anchor="center",
        )

        body = tk.Frame(panel, bg="#efefef")
        body.pack(fill="both", expand=True, padx=18, pady=18)

        tk.Label(body, text="Welcome to BruhOS", bg="#efefef", fg="black", font=("Terminal", 20, "bold")).pack(
            anchor="w",
            pady=(0, 12),
        )
        tk.Label(
            body,
            text=(
                "setup.ini was missing, so BruhOS reinstalled its setup data.\n\n"
                "Drives B and C were factory reset during recovery.\n"
                "Move important files out of C before deleting setup.ini in the future."
            ),
            justify="left",
            bg="#efefef",
            fg="black",
            font=("Terminal", 13),
        ).pack(anchor="w", pady=(0, 18))

        form = tk.Frame(body, bg="#efefef")
        form.pack(anchor="w", fill="x")
        tk.Label(form, text="Owner Name", bg="#efefef", font=("Terminal", 13, "bold")).grid(row=0, column=0, sticky="w", pady=6)
        tk.Label(form, text="Computer Name", bg="#efefef", font=("Terminal", 13, "bold")).grid(row=1, column=0, sticky="w", pady=6)

        owner_var = tk.StringVar(value="Owner")
        computer_var = tk.StringVar(value="BruhOS PC")
        owner_entry = tk.Entry(form, textvariable=owner_var, font=("Terminal", 13), width=28)
        computer_entry = tk.Entry(form, textvariable=computer_var, font=("Terminal", 13), width=28)
        owner_entry.grid(row=0, column=1, sticky="w", padx=12, pady=6)
        computer_entry.grid(row=1, column=1, sticky="w", padx=12, pady=6)

        note_var = tk.StringVar(value="Finish setup to enter BruhOS.")
        tk.Label(body, textvariable=note_var, bg="#efefef", fg="black", font=("Terminal", 12)).pack(anchor="w", pady=(18, 10))

        def finish_setup():
            owner = owner_var.get().strip() or "Owner"
            computer = computer_var.get().strip() or "BruhOS PC"
            write_setup_ini(owner_name=owner, computer_name=computer)
            note_var.set(f"Setup complete for {owner}. Opening BruhOS...")
            self.root.after(600, self.close_setup_screen)

        button_row = tk.Frame(body, bg="#efefef")
        button_row.pack(anchor="w", pady=8)
        tk.Button(
            button_row,
            text="FINISH SETUP",
            command=finish_setup,
            bg="#1400ff",
            fg="white",
            relief="raised",
            font=("Terminal", 14, "bold"),
            padx=18,
        ).pack(side="left")

    def close_setup_screen(self):
        if self.setup_overlay is not None and self.setup_overlay.winfo_exists():
            self.setup_overlay.destroy()
        self.setup_overlay = None
        self.needs_setup = False
        self.ensure_file_manager_open()

    def tick_clock(self):
        if self.clock_label is not None:
            self.clock_label.config(text=datetime.now().strftime("%H:%M:%S  %m/%d/%Y"))
        self.root.after(1000, self.tick_clock)

    def build_desktop_icons(self):
        icon_specs = [
            ("FILE\nMANAGER", self.open_file_manager, None),
            ("TEXT\nEDITOR", self.open_text_editor, None),
            ("NOTEPAD", self.open_notepad, None),
            ("GAMES", self.open_games_hub, None),
            ("CLOCK", self.open_clock, None),
            ("CAMERA", self.open_camera, None),
            ("TERMINAL", self.open_terminal, "terminal_file"),
        ]
        for index, (label, action, icon_kind) in enumerate(icon_specs):
            frame = tk.Frame(self.desktop, bg="#005ba6")
            frame._icon_place = {"x": 28, "y": 30 + index * 88, "width": 120, "height": 72}
            self.desktop_icon_frames.append(frame)

            if icon_kind is None:
                icon = tk.Canvas(frame, width=36, height=36, bg="#005ba6", highlightthickness=0)
                icon.pack(side="left", padx=(0, 8))
                icon.create_rectangle(6, 6, 30, 30, fill="#f5f5f5", outline="#6d6d6d", width=2)
                icon.create_rectangle(6, 6, 30, 14, fill="#1400ff", outline="#6d6d6d", width=2)
            else:
                icon_image = self.get_file_icon(icon_kind, size="small")
                icon = tk.Label(frame, image=icon_image, bg="#005ba6")
                icon.image = icon_image
                icon.pack(side="left", padx=(0, 8))

            text = tk.Label(frame, text=label, bg="#005ba6", fg="white", font=("Terminal", 12), justify="left")
            text.pack(side="left")

            for widget in (frame, icon, text):
                widget.bind("<Double-Button-1>", lambda event, cb=action: cb())

    def reveal_shell_elements(self):
        staged_items = []
        for frame in self.desktop_icon_frames:
            staged_items.append(("icon", frame))
        staged_items.append(("taskbar", self.taskbar))

        def show_next(index=0):
            if index >= len(staged_items):
                if self.needs_setup:
                    self.show_setup_screen()
                else:
                    self.ensure_file_manager_open()
                return
            kind, widget = staged_items[index]
            if kind == "icon":
                widget.place(**widget._icon_place)
            else:
                widget.pack(side="bottom", fill="x")
            self.root.after(110, lambda: show_next(index + 1))

        show_next()

    def get_next_layout_key(self, title):
        if title == "File Manager":
            return "center"
        layout_cycle = ["left", "right", "top_left", "top_right", "bottom_left", "bottom_right", "center"]
        key = layout_cycle[self.next_layout_index % len(layout_cycle)]
        self.next_layout_index += 1
        return key

    def create_window(self, title, width=540, height=380, bg="#f4f4f4", x=80, y=80, app_name=None):
        window = InternalWindow(self, title=title, width=width, height=height, bg=bg, x=x, y=y, app_name=app_name)
        self.windows.append(window)
        window.layout_key = self.get_next_layout_key(title)
        self.apply_window_layout(window, window.layout_key)
        self.refresh_taskbar_buttons()
        return window

    def refresh_taskbar_buttons(self):
        for widget in self.task_button_strip.winfo_children():
            widget.destroy()
        app_groups = self.get_taskbar_groups()
        max_visible = 11
        max_offset = max(0, len(app_groups) - max_visible)
        self.taskbar_offset = max(0, min(self.taskbar_offset, max_offset))
        visible_groups = app_groups[self.taskbar_offset : self.taskbar_offset + max_visible]

        for group_key, windows in visible_groups:
            visible = any(not window.minimized for window in windows)
            icon_kind = self.get_taskbar_icon_kind(group_key)
            image = self.get_file_icon(icon_kind, size="small")
            button = tk.Button(
                self.task_button_strip,
                image=image,
                command=lambda g=group_key, w=windows: self.activate_taskbar_group(g, w),
                bg="#1400ff" if visible else "#9e9e9e",
                relief="raised",
                width=44,
                height=40,
            )
            button.image = image
            button.pack(side="left", padx=3, pady=6)

        if self.taskbar_left_button is not None:
            self.taskbar_left_button.config(state=tk.NORMAL if self.taskbar_offset > 0 else tk.DISABLED)
        if self.taskbar_right_button is not None:
            self.taskbar_right_button.config(state=tk.NORMAL if self.taskbar_offset < max_offset else tk.DISABLED)

    def toggle_window(self, window):
        if window.minimized:
            window.restore()
        else:
            window.minimize()

    def scroll_taskbar(self, direction):
        self.taskbar_offset = max(0, self.taskbar_offset + direction)
        self.refresh_taskbar_buttons()

    def get_taskbar_groups(self):
        groups = {}
        for window in self.windows:
            key = self.get_window_group_name(window)
            groups.setdefault(key, []).append(window)
        return list(groups.items())

    def get_window_group_name(self, window):
        name = f"{window.app_name} {window.title}".lower()
        if "file manager" in name:
            return "file_manager"
        if "pages" in name:
            return "pages"
        if "neo web" in name:
            return "neo_web"
        if "keynote" in name:
            return "keynote"
        if "numbers" in name:
            return "numbers"
        if "itunes" in name:
            return "itunes"
        if "essentials" in name:
            return "essentials"
        if "camera" in name:
            return "camera"
        if "clock" in name:
            return "clock"
        if "games" in name:
            return "games"
        if "notepad" in name:
            return "notepad"
        if "text editor" in name:
            return "text_editor"
        if "terminal" in name:
            return "terminal"
        return window.app_name.lower().replace(" ", "_")

    def get_taskbar_icon_kind(self, group_key):
        icon_map = {
            "file_manager": "folder",
            "pages": "pages_app",
            "neo_web": "neo_app",
            "keynote": "keynote_app",
            "numbers": "numbers_app",
            "itunes": "itunes_app",
            "essentials": "essentials_app",
            "camera": "bruh_app",
            "clock": "bruh_app",
            "games": "bruh_app",
            "notepad": "text_file",
            "text_editor": "text_file",
            "terminal": "terminal_file",
        }
        return icon_map.get(group_key, "bruh_app")

    def activate_taskbar_group(self, group_key, windows):
        if len(windows) == 1:
            self.toggle_window(windows[0])
            return
        menu = tk.Menu(self.root, tearoff=0, font=("Terminal", 10))
        for window in windows:
            menu.add_command(label=window.title[:40], command=lambda w=window: self.focus_window_instance(w))
        x = self.task_button_strip.winfo_rootx()
        y = self.taskbar.winfo_rooty()
        menu.tk_popup(x + 20, y - 10)

    def focus_window_instance(self, window):
        window.restore()
        window.tkraise()

    def get_window_context_actions(self, window):
        actions = []
        if window.context_actions:
            actions.extend(window.context_actions)
        actions.extend(
            [
                ("Restore", window.restore),
                ("Minimize", window.minimize),
                ("Close", window.close),
            ]
        )
        return actions

    def apply_window_layout(self, window, layout):
        desktop_width = self.desktop.winfo_width() or self.root.winfo_width()
        desktop_height = self.desktop.winfo_height() or max(1, self.root.winfo_height() - 54)
        window.layout_key = layout

        if window.minimized:
            window.minimized = False

        if layout == "center":
            x, y, width, height = 0, 0, desktop_width, desktop_height
        elif layout == "left":
            x, y, width, height = 0, 0, desktop_width // 2, desktop_height
        elif layout == "right":
            x, y, width, height = desktop_width // 2, 0, desktop_width - (desktop_width // 2), desktop_height
        elif layout == "top_left":
            x, y, width, height = 0, 0, desktop_width // 2, desktop_height // 2
        elif layout == "top_right":
            x, y, width, height = desktop_width // 2, 0, desktop_width - (desktop_width // 2), desktop_height // 2
        elif layout == "bottom_left":
            x, y, width, height = 0, desktop_height // 2, desktop_width // 2, desktop_height - (desktop_height // 2)
        else:
            x, y, width, height = (
                desktop_width // 2,
                desktop_height // 2,
                desktop_width - (desktop_width // 2),
                desktop_height - (desktop_height // 2),
            )

        window.place(x=x, y=y, width=max(220, width), height=max(160, height))
        window.tkraise()
        self.refresh_taskbar_buttons()

    def run_installer(self, installer_path, on_complete=None):
        config = INSTALLER_TARGETS.get(installer_path.name.lower())
        if config is None:
            messagebox.showinfo("Installer", f"BruhOS does not recognize this installer yet:\n{installer_path.name}")
            return

        app_name = config["display_name"]
        accepted = messagebox.askyesno(
            f"{app_name} Setup",
            (
                f"{app_name} End-User Licence Agreement\n\n"
                "You must agree to the company's end-user licence agreement to continue.\n\n"
                "Do you agree?"
            ),
        )
        if not accepted:
            messagebox.showinfo(f"{app_name} Setup", "Installation cancelled because the licence agreement was not accepted.")
            return

        make_backup = messagebox.askyesno(
            f"{app_name} Setup",
            f"Can BruhOS create an installation backup for {app_name} in C:?",
        )
        if make_backup:
            backup_dir = USER_DATA_DIR / "Installer Backups"
            backup_dir.mkdir(parents=True, exist_ok=True)
            backup_file = backup_dir / f"{app_name}_backup.txt"
            backup_file.write_text(
                f"Backup record for {app_name}\nSource installer={installer_path.name}\nCreated={datetime.now().isoformat()}\n",
                encoding="utf-8",
            )

        progress_win = self.create_window(f"{app_name} Setup", width=420, height=190, bg="#efefef", x=180, y=120)
        tk.Label(
            progress_win.content,
            text=f"Installing {app_name}...",
            bg="#efefef",
            fg="black",
            font=("Terminal", 15, "bold"),
        ).pack(anchor="w", padx=14, pady=(16, 10))

        progress_label_var = tk.StringVar(value="Preparing installer...")
        tk.Label(progress_win.content, textvariable=progress_label_var, bg="#efefef", fg="black", font=("Terminal", 11)).pack(
            anchor="w",
            padx=14,
            pady=(0, 10),
        )

        progress = ttk.Progressbar(progress_win.content, mode="determinate", maximum=100, length=360)
        progress.pack(padx=14, pady=(0, 14))

        steps = [
            (20, "Checking installation files..."),
            (45, "Creating application folder entry..."),
            (75, "Writing installed app files..."),
            (100, "Finishing installation..."),
        ]

        def animate_to(target_value, label, callback=None):
            progress_label_var.set(label)

            def tick():
                current = int(progress["value"])
                if current >= target_value:
                    if callable(callback):
                        callback()
                    return
                progress["value"] = current + 1
                self.root.after(20, tick)

            tick()

        def advance(index=0):
            value, label = steps[index]
            if index < len(steps) - 1:
                animate_to(value, label, callback=lambda: self.root.after(120, lambda: advance(index + 1)))
                return

            def finish_install():
                target = INSTALLED_DIR / config["target_name"]
                target.write_text(config["contents"], encoding="utf-8")
                progress_win.close()
                messagebox.showinfo(f"{app_name} Setup", f"{app_name} has been installed in B:\\Installed.")
                if callable(on_complete):
                    on_complete()

            animate_to(value, label, callback=finish_install)

        advance()

    def launch_bruh_app(self, app_path):
        app_name = get_bruh_app_name(app_path).lower()
        if app_name == "text editor":
            self.open_text_editor()
            return
        if app_name == "notepad":
            self.open_notepad()
            return
        if app_name in {"games", "gaming"}:
            self.open_games_hub()
            return
        if app_name == "clock":
            self.open_clock()
            return
        if app_name == "camera":
            self.open_camera()
            return
        if app_name == "terminal":
            self.open_terminal()
            return
        if app_name in {"neo web", "neo web by lucienco"}:
            self.open_neo_web()
            return
        if app_name == "itunes":
            self.open_itunes()
            return
        if app_name == "essentials":
            self.open_essentials()
            return
        if app_name == "keynote":
            self.open_keynote()
            return
        if app_name == "numbers":
            self.open_numbers()
            return
        if app_name == "pages":
            self.open_pages()
            return
        self.open_text_editor(filepath=app_path)

    def open_file_manager(self):
        self.ensure_file_manager_open()

    def ensure_file_manager_open(self):
        if self.file_manager_window is not None and self.file_manager_window.window.winfo_exists():
            self.file_manager_window.window.restore()
            self.file_manager_window.window.tkraise()
            return self.file_manager_window
        self.file_manager_window = FileManagerWindow(self)
        return self.file_manager_window

    def get_terminal_drive_root(self, path):
        path = Path(path)
        for drive in (A_DRIVE, B_DRIVE, C_DRIVE):
            if path == drive or drive in path.parents:
                return drive
        return None

    def normalize_terminal_path(self, base_path, parts):
        current = Path(base_path)
        root = self.get_terminal_drive_root(current) or current
        for raw_part in parts:
            part = raw_part.strip()
            if not part or part == ".":
                continue
            if part == "..":
                if current != root:
                    current = current.parent
                continue
            current = current / part
        return current

    def resolve_terminal_path(self, raw_path, current_dir):
        text = (raw_path or "").strip().strip("\"'")
        if not text:
            return Path(current_dir)

        normalized = text.replace("/", "\\")
        if len(normalized) >= 2 and normalized[1] == ":" and normalized[0].upper() in {"A", "B", "C"}:
            drive_root = {"A": A_DRIVE, "B": B_DRIVE, "C": C_DRIVE}[normalized[0].upper()]
            remainder = normalized[2:].lstrip("\\")
            return self.normalize_terminal_path(drive_root, remainder.split("\\"))
        return self.normalize_terminal_path(current_dir, normalized.split("\\"))

    def get_terminal_launchers(self):
        return {
            "filemanager": self.open_file_manager,
            "files": self.open_file_manager,
            "texteditor": self.open_text_editor,
            "notepad": self.open_notepad,
            "games": self.open_games_hub,
            "clock": self.open_clock,
            "camera": self.open_camera,
            "terminal": self.open_terminal,
            "neo": self.open_neo_web,
            "neoweb": self.open_neo_web,
            "browser": self.open_neo_web,
            "pages": self.open_pages,
            "itunes": self.open_itunes,
            "essentials": self.open_essentials,
            "numbers": self.open_numbers,
            "keynote": self.open_keynote,
        }

    def execute_terminal_script(self, script_path, session, write_line, depth=0):
        path = Path(script_path)
        if depth >= TERMINAL_SCRIPT_DEPTH_LIMIT:
            write_line("Terminal error: script recursion limit reached.")
            return True
        if not path.exists() or path.is_dir():
            write_line(f"Script not found: {format_bruhos_path(path)}")
            return True
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as exc:
            write_line(f"Unable to read script: {exc}")
            return True

        for raw_line in lines:
            command = raw_line.strip()
            if not command or command.startswith("#"):
                continue
            write_line(f">{command}")
            keep_open = self.run_terminal_command(command, session, write_line, script_depth=depth + 1)
            if not keep_open:
                return False
        return True

    def run_terminal_command(self, command_line, session, write_line, script_depth=0):
        cleaned = command_line.strip()
        if not cleaned:
            return True

        pieces = cleaned.split(maxsplit=1)
        command = pieces[0].lower()
        arg_text = pieces[1] if len(pieces) > 1 else ""
        current_dir = session["cwd"]

        if command in {"help", "?"}:
            write_line("help  cls  ver  date  time  whoami  hostname  pwd  drives")
            write_line("dir [path]  cd [path]  type <file>  echo <text>")
            write_line("open <app>  run <script.sh>  exit")
            return True

        if command in {"cls", "clear"}:
            session["clear_screen"]()
            return True

        if command == "ver":
            write_line(f"BruhOS Terminal {BUILD_LABEL}")
            return True

        if command == "date":
            write_line(datetime.now().strftime("%m/%d/%Y"))
            return True

        if command == "time":
            write_line(datetime.now().strftime("%H:%M:%S"))
            return True

        if command == "whoami":
            write_line(read_setup_ini_values().get("owner", "Owner"))
            return True

        if command == "hostname":
            write_line(read_setup_ini_values().get("computer_name", "BruhOS PC"))
            return True

        if command == "pwd":
            write_line(format_bruhos_path(current_dir))
            return True

        if command == "drives":
            write_line("A:\\")
            write_line("B:\\")
            write_line("C:\\")
            return True

        if command in {"dir", "ls"}:
            target = self.resolve_terminal_path(arg_text, current_dir) if arg_text else current_dir
            if not target.exists():
                write_line(f"Path not found: {format_bruhos_path(target)}")
                return True
            if target.is_file():
                write_line(target.name)
                return True
            entries = sorted(target.iterdir(), key=lambda item: (not item.is_dir(), item.name.lower()))
            write_line(f"Directory of {format_bruhos_path(target)}")
            if not entries:
                write_line("  <empty>")
                return True
            for entry in entries:
                label = "<DIR>" if entry.is_dir() else "     "
                write_line(f"  {label}  {entry.name}")
            return True

        if command == "cd":
            if not arg_text:
                write_line(format_bruhos_path(current_dir))
                return True
            target = self.resolve_terminal_path(arg_text, current_dir)
            if not target.exists():
                write_line(f"Path not found: {format_bruhos_path(target)}")
                return True
            if not target.is_dir():
                write_line(f"Not a directory: {format_bruhos_path(target)}")
                return True
            session["cwd"] = target
            write_line(format_bruhos_path(target))
            return True

        if command in {"type", "cat"}:
            if not arg_text:
                write_line("Usage: type <file>")
                return True
            target = self.resolve_terminal_path(arg_text, current_dir)
            if not target.exists():
                write_line(f"File not found: {format_bruhos_path(target)}")
                return True
            if target.is_dir():
                write_line(f"Cannot read directory: {format_bruhos_path(target)}")
                return True
            try:
                contents = target.read_text(encoding="utf-8", errors="replace").splitlines()
            except OSError as exc:
                write_line(f"Unable to read file: {exc}")
                return True
            if not contents:
                write_line("<empty file>")
                return True
            for line in contents:
                write_line(line)
            return True

        if command == "echo":
            write_line(arg_text)
            return True

        if command == "open":
            if not arg_text:
                write_line("Usage: open <app>")
                return True
            launcher = self.get_terminal_launchers().get(arg_text.replace(" ", "").lower())
            if launcher is None:
                write_line(f"Unknown app: {arg_text}")
                return True
            launcher()
            write_line(f"Opened {arg_text}.")
            return True

        if command == "run":
            if not arg_text:
                write_line("Usage: run <script.sh>")
                return True
            target = self.resolve_terminal_path(arg_text, current_dir)
            if target.suffix.lower() != ".sh":
                write_line("Only .sh scripts can be run in Terminal.")
                return True
            return self.execute_terminal_script(target, session, write_line, depth=script_depth)

        if command == "exit":
            return False

        write_line(f"Unknown command: {command}")
        write_line("Type help for a list of commands.")
        return True

    def open_terminal(self, script_path=None):
        title = "Terminal" if script_path is None else f"Terminal - {Path(script_path).name}"
        win = self.create_window(title, width=920, height=600, bg="#000000", x=42, y=26, app_name="Terminal")

        body = tk.Frame(win.content, bg="#000000")
        body.pack(fill="both", expand=True)

        output = tk.Text(
            body,
            bg="#000000",
            fg="#ffffff",
            insertbackground="#ffffff",
            wrap="word",
            relief="flat",
            bd=0,
            padx=18,
            pady=16,
            font=("Terminal", 26),
        )
        output.pack(fill="both", expand=True)
        output.configure(state="disabled")

        command_row = tk.Frame(body, bg="#000000")
        command_row.pack(fill="x", padx=18, pady=(0, 18))

        tk.Label(command_row, text=">", bg="#000000", fg="#ffffff", font=("Terminal", 28, "bold")).pack(side="left")
        command_var = tk.StringVar()
        command_entry = tk.Entry(
            command_row,
            textvariable=command_var,
            bg="#000000",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
            bd=0,
            font=("Terminal", 28),
        )
        command_entry.pack(side="left", fill="x", expand=True, padx=(6, 0))

        def focus_terminal_input(_event=None):
            command_entry.focus_force()
            command_entry.icursor(tk.END)
            return None

        session = {"cwd": Path(script_path).parent if script_path is not None else USER_DATA_DIR}

        def write_line(text=""):
            output.configure(state="normal")
            output.insert(tk.END, f"{text}\n")
            output.see(tk.END)
            output.configure(state="disabled")

        def clear_screen():
            output.configure(state="normal")
            output.delete("1.0", tk.END)
            output.configure(state="disabled")

        session["clear_screen"] = clear_screen

        write_line("BruhOS Terminal")
        write_line(TERMINAL_COPYRIGHT)
        write_line("")
        write_line("Type help for a list of commands")
        write_line("")

        def submit_command(_event=None):
            command_text = command_var.get()
            command_var.set("")
            write_line(f">{command_text}")
            keep_open = self.run_terminal_command(command_text, session, write_line)
            if keep_open:
                focus_terminal_input()
                return "break"
            win.close()
            return "break"

        command_entry.bind("<Return>", submit_command)
        for widget in (win, win.content, body, output, command_row):
            widget.bind("<Button-1>", focus_terminal_input, add="+")
        output.bind("<Key>", lambda _event: "break")
        win.after(10, focus_terminal_input)
        win.after(120, focus_terminal_input)

        if script_path is not None:
            write_line(f"Running {format_bruhos_path(script_path)}")
            keep_open = self.execute_terminal_script(script_path, session, write_line)
            if not keep_open:
                win.close()
                return
            write_line("")

    def confirm_shutdown(self):
        shut_down = messagebox.askyesno(
            "BruhOS",
            "File Manager is the BruhOS shell.\n\nClosing it will shut down BruhOS.\n\nDo you want to shut down?",
        )
        if shut_down:
            self.root.destroy()
            return True
        return False

    def open_text_editor(self, filepath=None):
        title = "Text Editor" if filepath is None else f"Text Editor - {Path(filepath).name}"
        win = self.create_window(title, width=620, height=450, bg="#f0f0f0", x=96, y=50)

        toolbar = tk.Frame(win.content, bg="#d0d0d0")
        toolbar.pack(fill="x", padx=8, pady=8)

        status_var = tk.StringVar(value="Ready")
        text = tk.Text(win.content, wrap="word", undo=True, font=("Terminal", 14), bg="white", fg="black")
        text.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        status = tk.Label(win.content, textvariable=status_var, anchor="w", bg="#e7e7e7", font=("Terminal", 11), padx=8)
        status.pack(fill="x", padx=8, pady=(0, 8))

        current = {"path": Path(filepath) if filepath else None}

        def load_file(path):
            text.delete("1.0", tk.END)
            text.insert("1.0", Path(path).read_text(encoding="utf-8", errors="replace"))
            current["path"] = Path(path)
            status_var.set(f"Opened {path}")

        def save_file(save_as=False):
            path = current["path"]
            if save_as or path is None:
                chosen = filedialog.asksaveasfilename(
                    initialdir=str(USER_DATA_DIR),
                    defaultextension=".txt",
                    filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
                )
                if not chosen:
                    return
                path = Path(chosen)
                current["path"] = path
            path.write_text(text.get("1.0", tk.END), encoding="utf-8")
            status_var.set(f"Saved {path}")

        def open_file():
            chosen = filedialog.askopenfilename(initialdir=str(USER_DATA_DIR))
            if chosen:
                load_file(chosen)

        for label, callback in (
            ("OPEN", open_file),
            ("SAVE", save_file),
            ("SAVE AS", lambda: save_file(True)),
        ):
            tk.Button(toolbar, text=label, command=callback, bg="#d8d8d8", relief="raised", font=("Terminal", 12)).pack(
                side="left",
                padx=4,
            )

        if filepath:
            load_file(filepath)

    def open_itunes(self):
        win = self.create_window("iTunes", width=560, height=380, bg="#f7f7f7", x=120, y=70)
        tk.Label(win.content, text="iTunes", bg="#f7f7f7", fg="black", font=("Terminal", 22, "bold")).pack(
            anchor="w",
            padx=14,
            pady=(14, 8),
        )
        tk.Label(
            win.content,
            text="Buy and listen to music, and restore your iPhone or iPad.",
            bg="#f7f7f7",
            fg="black",
            font=("Terminal", 12),
            justify="left",
        ).pack(anchor="w", padx=14)
        library = tk.Listbox(win.content, font=("Terminal", 12))
        library.pack(fill="both", expand=True, padx=14, pady=12)
        for item in ("Bruh Anthem", "Setup Jam", "Retro Boot Theme", "Restore Tone"):
            library.insert(tk.END, item)
        buttons = tk.Frame(win.content, bg="#f7f7f7")
        buttons.pack(fill="x", padx=14, pady=(0, 14))
        tk.Button(buttons, text="BUY", bg="#d8d8d8", font=("Terminal", 12)).pack(side="left", padx=(0, 8))
        tk.Button(buttons, text="PLAY", bg="#d8d8d8", font=("Terminal", 12)).pack(side="left", padx=(0, 8))
        tk.Button(buttons, text="RESTORE DEVICE", bg="#d8d8d8", font=("Terminal", 12)).pack(side="left")

    def open_essentials(self):
        win = self.create_window("Essentials", width=560, height=380, bg="#f5f7ff", x=130, y=80)
        tk.Label(win.content, text="Apple Business Essentials", bg="#f5f7ff", fg="black", font=("Terminal", 18, "bold")).pack(
            anchor="w",
            padx=14,
            pady=(14, 8),
        )
        tree = tk.Listbox(win.content, font=("Terminal", 12))
        tree.pack(fill="both", expand=True, padx=14, pady=12)
        for item in ("Office iPad 01", "Office iPhone 02", "Front Desk Mac", "Warehouse iPad 03"):
            tree.insert(tk.END, item)
        buttons = tk.Frame(win.content, bg="#f5f7ff")
        buttons.pack(fill="x", padx=14, pady=(0, 14))
        tk.Button(buttons, text="REFRESH", bg="#d8d8d8", font=("Terminal", 12)).pack(side="left", padx=(0, 8))
        tk.Button(buttons, text="LOCK DEVICE", bg="#d8d8d8", font=("Terminal", 12)).pack(side="left", padx=(0, 8))
        tk.Button(buttons, text="DETAILS", bg="#d8d8d8", font=("Terminal", 12)).pack(side="left")

    def open_keynote(self):
        self.open_text_editor()

    def open_numbers_about_window(self):
        about = self.create_window("About Numbers", width=430, height=260, bg="#f5f5f5", x=170, y=88)
        tk.Label(about.content, text="Apple Numbers", bg="#f5f5f5", fg="black", font=("Terminal", 20, "bold")).pack(
            anchor="w",
            padx=14,
            pady=(14, 8),
        )
        tk.Label(
            about.content,
            text=(
                "BruhOS Numbers Preview\n\n"
                "Create spreadsheet-style documents, browse templates,\n"
                "and open .xlsx files from your C: drive.\n"
                "This build focuses on quick editing and layout tools."
            ),
            bg="#f5f5f5",
            fg="black",
            justify="left",
            font=("Terminal", 11),
        ).pack(anchor="w", padx=14)

    def open_numbers(self, initial_mode="templates"):
        win = self.create_window("Apple Numbers", width=1020, height=660, bg="#d4d4d4", x=70, y=28, app_name="Numbers")
        state = {
            "mode": initial_mode,
            "current_folder": USER_DATA_DIR,
            "banner_visible": True,
        }

        root = win.content
        root.columnconfigure(0, weight=0)
        root.columnconfigure(1, weight=1)
        root.rowconfigure(0, weight=1)

        left = tk.Frame(root, bg="#d4d4d4", width=430)
        left.grid(row=0, column=0, sticky="nsew")
        left.grid_propagate(False)

        right = tk.Frame(root, bg="white")
        right.grid(row=0, column=1, sticky="nsew")
        right.rowconfigure(1, weight=1)
        right.columnconfigure(0, weight=1)

        tree_container = tk.Frame(left, bg="#d4d4d4")
        tree_container.pack(fill="both", expand=True, padx=18, pady=18)

        def open_creator_studio_info():
            messagebox.showinfo(
                "Creator Studio",
                "Apple Creator Studio is not available yet in BruhOS.\nThis banner is here as a preview.",
            )

        def draw_card_icon(canvas, kind):
            canvas.delete("all")
            if kind == "blank_dark":
                canvas.create_polygon(26, 10, 78, 10, 78, 62, 62, 76, 26, 76, fill="#000000", outline="#555555", width=2)
                canvas.create_polygon(62, 62, 78, 62, 62, 76, fill="#111111", outline="#555555", width=2)
                return
            canvas.image = self.get_file_icon("text_file", size="small")
            canvas.create_image(52, 42, image=canvas.image)
            if kind == "table_chart":
                canvas.create_rectangle(28, 18, 74, 52, outline="#6d6d6d", width=2)
                canvas.create_line(28, 30, 74, 30, fill="#6d6d6d", width=2)
                canvas.create_line(28, 40, 74, 40, fill="#6d6d6d", width=2)
                canvas.create_line(42, 18, 42, 52, fill="#6d6d6d", width=2)
                canvas.create_line(56, 18, 56, 52, fill="#6d6d6d", width=2)
                canvas.create_rectangle(34, 8, 42, 22, fill="#4f83ff", outline="")
                canvas.create_rectangle(46, 2, 54, 22, fill="#9ac57e", outline="")
                canvas.create_rectangle(58, 12, 66, 22, fill="#4f83ff", outline="")
            elif kind == "budget":
                canvas.create_rectangle(28, 12, 74, 46, outline="#6d6d6d", width=2)
                for y in (22, 30, 38):
                    canvas.create_line(28, y, 74, y, fill="#6d6d6d", width=2)
                canvas.create_line(42, 12, 42, 46, fill="#6d6d6d", width=2)
                canvas.create_arc(34, 48, 72, 86, start=0, extent=90, outline="#15ff00", style="arc", width=5)
                canvas.create_arc(34, 48, 72, 86, start=90, extent=90, outline="#ff4b4b", style="arc", width=5)
                canvas.create_arc(34, 48, 72, 86, start=180, extent=90, outline="#4f83ff", style="arc", width=5)
                canvas.create_arc(34, 48, 72, 86, start=270, extent=90, outline="#ffdf3c", style="arc", width=5)

        def open_numbers_document(path=None, template_name=None):
            if path is not None:
                add_numbers_recent_path(path)
                self.open_numbers_editor(filepath=path)
                return

            target_name = template_name or "Spreadsheet"
            target = USER_DATA_DIR / f"{target_name}.xlsx"
            counter = 2
            while target.exists():
                target = USER_DATA_DIR / f"{target_name} {counter}.xlsx"
                counter += 1
            if template_name == "Table & Chart":
                target.write_text("Quarter\tSales\tGrowth\nQ1\t120\t4%\nQ2\t145\t8%\nQ3\t161\t11%\n", encoding="utf-8")
            elif template_name == "Simple Budget":
                target.write_text("Category\tPlanned\tActual\nRent\t1200\t1200\nFood\t450\t430\nFun\t120\t90\n", encoding="utf-8")
            else:
                target.write_text("", encoding="utf-8")
            add_numbers_recent_path(target)
            self.open_numbers_editor(filepath=target, dark_template=(template_name == "Blank (dark)"))

        nav = tk.Frame(tree_container, bg="#d0d0d0")
        nav.pack(fill="x")
        mode_buttons = {}

        def set_mode(mode):
            state["mode"] = mode
            refresh_left_tree()
            refresh_right_panel()

        for label, mode in (("Templates", "templates"), ("Recent", "recent"), ("C:", "c")):
            button = tk.Button(
                nav,
                text=label,
                command=lambda m=mode: set_mode(m),
                anchor="w",
                bg="#1eff00" if mode == state["mode"] else "#ececec",
                fg="white" if mode == state["mode"] else "black",
                relief="flat",
                activebackground="#1eff00",
                activeforeground="white",
                font=("Terminal", 18),
                padx=18,
                pady=10,
            )
            button.pack(fill="x", pady=1)
            mode_buttons[mode] = button

        tree_frame = tk.Frame(tree_container, bg="#d4d4d4")
        tree_frame.pack(fill="both", expand=True)

        footer_button = tk.Button(
            left,
            text="About Numbers",
            command=self.open_numbers_about_window,
            anchor="w",
            bg="#f2f2f2",
            relief="flat",
            font=("Terminal", 18),
            padx=18,
            pady=12,
        )
        footer_button.pack(side="bottom", fill="x", padx=30, pady=30)

        banner_frame = tk.Frame(right, bg="#1eff00", height=84)
        banner_frame.grid(row=0, column=0, sticky="ew")
        banner_frame.grid_propagate(False)
        banner_frame.columnconfigure(1, weight=1)
        tk.Button(banner_frame, text="X", command=lambda: (banner_frame.grid_remove(), state.__setitem__("banner_visible", False)), bg="#a5a5a5", relief="flat", font=("Terminal", 22, "bold"), fg="white").grid(row=0, column=0, sticky="ns")
        tk.Label(banner_frame, text="Try Creator Studio", bg="#1eff00", fg="white", font=("Terminal", 24, "bold")).grid(row=0, column=1, sticky="nsew")
        tk.Button(banner_frame, text=">", command=open_creator_studio_info, bg="#a5a5a5", relief="flat", font=("Terminal", 22, "bold"), fg="white").grid(row=0, column=2, sticky="ns")

        cards_host = tk.Frame(right, bg="white")
        cards_host.grid(row=1, column=0, sticky="nsew")
        cards_host.columnconfigure(0, weight=1)
        cards_host.rowconfigure(0, weight=1)
        cards_canvas = tk.Canvas(cards_host, bg="white", highlightthickness=0)
        cards_canvas.grid(row=0, column=0, sticky="nsew")
        cards_inner = tk.Frame(cards_canvas, bg="white")
        cards_canvas.create_window((0, 0), window=cards_inner, anchor="nw")
        cards_inner.bind("<Configure>", lambda _event: cards_canvas.configure(scrollregion=cards_canvas.bbox("all")))

        def refresh_left_tree():
            for button_mode, button in mode_buttons.items():
                selected = button_mode == state["mode"]
                button.configure(bg="#1eff00" if selected else "#ececec", fg="white" if selected else "black")

            for widget in tree_frame.winfo_children():
                widget.destroy()

            if state["mode"] != "c":
                return

            def add_folder_row(path, depth=0):
                row = tk.Frame(tree_frame, bg="#ececec")
                row.pack(fill="x", pady=1)
                tk.Label(row, text="-" if depth == 0 else " ", bg="#000000", fg="white", width=2, font=("Terminal", 17, "bold")).pack(side="left", padx=(depth * 18, 8), pady=5)
                label = tk.Label(row, text=("C:" if path == USER_DATA_DIR else path.name), bg="#ececec", fg="black", anchor="w", font=("Terminal", 18))
                label.pack(side="left", fill="x", expand=True, pady=5)
                label.bind("<Button-1>", lambda _event, p=path: open_folder_mode(p))

                for child in sorted([item for item in path.iterdir() if item.is_dir()], key=lambda p: p.name.lower()):
                    add_folder_row(child, depth + 1)

            add_folder_row(USER_DATA_DIR, 0)

        def open_folder_mode(path):
            state["mode"] = "c"
            state["current_folder"] = path
            refresh_left_tree()
            refresh_right_panel()

        def create_template_card(parent, title, kind, command):
            card = tk.Frame(parent, bg="white")
            canvas = tk.Canvas(card, width=104, height=92, bg="white", highlightthickness=0)
            canvas.pack()
            draw_card_icon(canvas, kind)
            label = tk.Label(card, text=title, bg="white", fg="black", font=("Terminal", 18), justify="center")
            label.pack(pady=(10, 0))
            for widget in (card, canvas, label):
                widget.bind("<Button-1>", lambda _event: command())
            return card

        def refresh_right_panel():
            for widget in cards_inner.winfo_children():
                widget.destroy()

            items = []
            if state["mode"] == "templates":
                items = [
                    ("Blank", "blank", lambda: open_numbers_document(template_name="Blank")),
                    ("Blank (dark)", "blank_dark", lambda: open_numbers_document(template_name="Blank (dark)")),
                    ("Table & Chart", "table_chart", lambda: open_numbers_document(template_name="Table & Chart")),
                    ("Simple Budget", "budget", lambda: open_numbers_document(template_name="Simple Budget")),
                ]
            elif state["mode"] == "recent":
                items = [(path.stem, "table_chart", lambda p=path: open_numbers_document(path=p)) for path in get_numbers_recent_paths()]
                if not items:
                    tk.Label(cards_inner, text="No recent Numbers documents yet.", bg="white", fg="black", font=("Terminal", 16)).pack(anchor="nw", padx=40, pady=40)
                    return
            else:
                folder = state["current_folder"]
                entries = sorted(folder.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
                filtered = [item for item in entries if item.is_dir() or item.suffix.lower() == ".xlsx"]
                items = [
                    (
                        item.name,
                        "table_chart" if item.is_file() else "blank",
                        (lambda p=item: open_folder_mode(p)) if item.is_dir() else (lambda p=item: open_numbers_document(path=p)),
                    )
                    for item in filtered
                ]
                if not items:
                    tk.Label(cards_inner, text="No folders or Numbers-ready files here.", bg="white", fg="black", font=("Terminal", 16)).pack(anchor="nw", padx=40, pady=40)
                    return

            for index, (title, kind, command) in enumerate(items):
                row = index // 3
                column = index % 3
                card = create_template_card(cards_inner, title, kind, command)
                card.grid(row=row, column=column, padx=54, pady=28, sticky="n")

        refresh_left_tree()
        refresh_right_panel()

    def open_numbers_editor(self, filepath=None, dark_template=False):
        title = "Spreadsheet.xlsx - Apple Numbers" if filepath is None else f"{Path(filepath).name} - Apple Numbers"
        win = self.create_window(title, width=1200, height=760, bg="#d4d4d4", x=50, y=24, app_name="Numbers")
        state = {"path": Path(filepath) if filepath else None, "rows": 7, "cols": 5, "selected": (0, 0)}

        root = win.content
        root.columnconfigure(0, weight=1)
        root.columnconfigure(1, weight=0)
        root.rowconfigure(1, weight=1)

        formula_var = tk.StringVar(value="")

        formula_bar = tk.Frame(root, bg="#efefef", height=56)
        formula_bar.grid(row=0, column=0, sticky="ew")
        formula_bar.grid_propagate(False)
        tk.Label(formula_bar, text="f(x)=", bg="#efefef", fg="black", font=("Terminal", 24)).pack(side="left", padx=18)
        formula_entry = tk.Entry(formula_bar, textvariable=formula_var, relief="flat", bd=0, bg="#efefef", fg="black", font=("Terminal", 20))
        formula_entry.pack(side="left", fill="x", expand=True, padx=(0, 18), pady=8)

        sheet_shell = tk.Frame(root, bg="#d4d4d4")
        sheet_shell.grid(row=1, column=0, sticky="nsew")
        sheet_shell.columnconfigure(1, weight=1)
        sheet_shell.rowconfigure(1, weight=1)

        corner = tk.Frame(sheet_shell, bg="#d4d4d4", width=80, height=72)
        corner.grid(row=0, column=0, sticky="nsew")
        corner.grid_propagate(False)

        col_headers = tk.Frame(sheet_shell, bg="#ececec")
        col_headers.grid(row=0, column=1, sticky="ew")

        row_headers = tk.Frame(sheet_shell, bg="#ececec")
        row_headers.grid(row=1, column=0, sticky="ns")

        grid_host = tk.Frame(sheet_shell, bg="#d4d4d4")
        grid_host.grid(row=1, column=1, sticky="nsew")
        grid_host.grid_propagate(False)

        grid_frame = tk.Frame(grid_host, bg="white")
        grid_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        bottom_nav = tk.Frame(root, bg="#a5a5a5", height=72)
        bottom_nav.grid(row=2, column=0, sticky="ew")
        bottom_nav.grid_propagate(False)

        edit_pane_host = tk.Frame(root, bg="#d4d4d4", width=520)
        edit_pane_host.grid(row=0, column=1, rowspan=3, sticky="ns")
        edit_pane_host.grid_propagate(False)

        edit_canvas = tk.Canvas(edit_pane_host, bg="#d4d4d4", highlightthickness=0, width=520)
        edit_canvas.pack(side="left", fill="both", expand=True)
        edit_scroll = tk.Scrollbar(edit_pane_host, orient="vertical", command=edit_canvas.yview)
        edit_scroll.pack(side="right", fill="y")
        edit_canvas.configure(yscrollcommand=edit_scroll.set)
        edit_pane = tk.Frame(edit_canvas, bg="#d4d4d4")
        edit_canvas.create_window((0, 0), window=edit_pane, anchor="nw")
        edit_pane.bind("<Configure>", lambda _event: edit_canvas.configure(scrollregion=edit_canvas.bbox("all")))

        cells = {}
        cell_vars = {}
        selected_widgets = {"row": None, "col": None, "cell": None}
        visible_col_offset = tk.IntVar(value=0)
        visible_row_offset = tk.IntVar(value=0)
        max_visible_cols = 5
        max_visible_rows = 7

        def draw_up_icon(canvas, w, h):
            canvas.create_polygon(w * 0.5, h * 0.2, w * 0.18, h * 0.62, w * 0.36, h * 0.62, w * 0.36, h * 0.8, w * 0.64, h * 0.8, w * 0.64, h * 0.62, w * 0.82, h * 0.62, fill="#efefef", outline="#6d6d6d", width=2)

        def draw_down_icon(canvas, w, h):
            canvas.create_polygon(w * 0.18, h * 0.38, w * 0.36, h * 0.38, w * 0.36, h * 0.2, w * 0.64, h * 0.2, w * 0.64, h * 0.38, w * 0.82, h * 0.38, w * 0.5, h * 0.8, fill="#efefef", outline="#6d6d6d", width=2)

        def draw_left_icon(canvas, w, h):
            canvas.create_polygon(w * 0.72, h * 0.18, w * 0.3, h * 0.5, w * 0.72, h * 0.82, fill="#efefef", outline="#6d6d6d", width=2)
            canvas.create_rectangle(w * 0.24, h * 0.43, w * 0.7, h * 0.57, fill="#efefef", outline="#6d6d6d", width=2)

        def draw_right_icon(canvas, w, h):
            canvas.create_polygon(w * 0.28, h * 0.18, w * 0.7, h * 0.5, w * 0.28, h * 0.82, fill="#efefef", outline="#6d6d6d", width=2)
            canvas.create_rectangle(w * 0.3, h * 0.43, w * 0.76, h * 0.57, fill="#efefef", outline="#6d6d6d", width=2)

        def ensure_size(rows=None, cols=None):
            if rows is not None and rows > state["rows"]:
                state["rows"] = rows
            if cols is not None and cols > state["cols"]:
                state["cols"] = cols

        def col_name(index):
            name = ""
            current = index
            while True:
                name = chr(65 + (current % 26)) + name
                current = current // 26 - 1
                if current < 0:
                    break
            return name

        def serialize_grid():
            rows = []
            for row in range(state["rows"]):
                values = []
                for col in range(state["cols"]):
                    values.append(cell_vars.get((row, col), tk.StringVar(value="")).get())
                rows.append("\t".join(values).rstrip())
            return "\n".join(rows).rstrip() + "\n"

        def load_grid(path):
            text_data = path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""
            lines = text_data.splitlines()
            parsed = [line.split("\t") for line in lines] if lines else []
            row_count = max(7, len(parsed))
            col_count = max(5, max((len(row) for row in parsed), default=0))
            ensure_size(row_count, col_count)
            for row in range(state["rows"]):
                for col in range(state["cols"]):
                    value = parsed[row][col] if row < len(parsed) and col < len(parsed[row]) else ""
                    cell_vars.setdefault((row, col), tk.StringVar(value="")).set(value)

        def save_document(save_as=False):
            target = state["path"]
            if save_as or target is None:
                chosen = filedialog.asksaveasfilename(
                    initialdir=str(USER_DATA_DIR),
                    defaultextension=".xlsx",
                    filetypes=[("Numbers sheets", "*.xlsx"), ("All files", "*.*")],
                )
                if not chosen:
                    return
                target = Path(chosen)
                state["path"] = target
            target.write_text(serialize_grid(), encoding="utf-8")
            add_numbers_recent_path(target)
            win.title = f"{target.name} - Apple Numbers"
            win.title_label.config(text=win.title)
            messagebox.showinfo("Numbers", f"Saved:\n{target}")

        def open_document():
            chosen = filedialog.askopenfilename(initialdir=str(USER_DATA_DIR), filetypes=[("Numbers sheets", "*.xlsx"), ("All files", "*.*")])
            if chosen:
                self.open_numbers_editor(filepath=Path(chosen))

        def import_xlsx():
            open_document()

        def share_document():
            messagebox.showinfo(
                "Share",
                "Sharing requires a developer Apple ID and internet-enabled Apple services.\nThis feature is not available yet.",
            )

        def open_templates_home():
            self.open_numbers(initial_mode="templates")

        def new_blank_sheet():
            target = USER_DATA_DIR / "Spreadsheet.xlsx"
            counter = 2
            while target.exists():
                target = USER_DATA_DIR / f"Spreadsheet {counter}.xlsx"
                counter += 1
            target.write_text("", encoding="utf-8")
            add_numbers_recent_path(target)
            self.open_numbers_editor(filepath=target)

        def view_in_new_window():
            save_document()
            if state["path"] is not None:
                self.open_numbers_editor(filepath=state["path"])

        def set_selected(row, col):
            state["selected"] = (row, col)
            formula_var.set(cell_vars[(row, col)].get())
            if selected_widgets["row"] is not None:
                selected_widgets["row"].configure(bg="#ececec", fg="black")
            if selected_widgets["col"] is not None:
                selected_widgets["col"].configure(bg="#ececec", fg="black")
            if selected_widgets["cell"] is not None:
                selected_widgets["cell"].configure(highlightbackground="#6d6d6d", highlightthickness=1)
            row_offset = visible_row_offset.get()
            col_offset = visible_col_offset.get()
            if row_offset <= row < row_offset + max_visible_rows:
                selected_widgets["row"] = row_headers.grid_slaves(row=row - row_offset, column=0)[0]
                selected_widgets["row"].configure(bg="#1eff00", fg="white")
            if col_offset <= col < col_offset + max_visible_cols:
                selected_widgets["col"] = col_headers.grid_slaves(row=0, column=col - col_offset)[0]
                selected_widgets["col"].configure(bg="#1eff00", fg="white")
                selected_widgets["cell"] = cells[(row, col)]
                selected_widgets["cell"].configure(highlightbackground="#1eff00", highlightthickness=4)

        def sync_formula_to_cell(*_args):
            row, col = state["selected"]
            if (row, col) in cell_vars and formula_entry.focus_get() == formula_entry:
                cell_vars[(row, col)].set(formula_var.get())

        formula_var.trace_add("write", sync_formula_to_cell)

        def update_formula_from_cell(row, col, *_args):
            if state["selected"] == (row, col):
                formula_var.set(cell_vars[(row, col)].get())

        def redraw_grid():
            for widget in col_headers.winfo_children():
                widget.destroy()
            for widget in row_headers.winfo_children():
                widget.destroy()
            for widget in grid_frame.winfo_children():
                widget.destroy()
            cells.clear()

            row_offset = visible_row_offset.get()
            col_offset = visible_col_offset.get()

            for index in range(max_visible_cols):
                actual_col = col_offset + index
                header = tk.Label(col_headers, text=col_name(actual_col), bg="#ececec", fg="black", font=("Terminal", 18), width=8, height=2, relief="flat")
                header.grid(row=0, column=index, sticky="nsew")
            for index in range(max_visible_rows):
                actual_row = row_offset + index
                header = tk.Label(row_headers, text=str(actual_row + 1), bg="#ececec", fg="black", font=("Terminal", 18), width=4, height=2)
                header.grid(row=index, column=0, sticky="nsew")
                for col_index in range(max_visible_cols):
                    actual_col = col_offset + col_index
                    variable = cell_vars.setdefault((actual_row, actual_col), tk.StringVar(value=""))
                    variable.trace_add("write", lambda *_args, r=actual_row, c=actual_col: update_formula_from_cell(r, c))
                    entry = tk.Entry(
                        grid_frame,
                        textvariable=variable,
                        bg="#111111" if dark_template else "white",
                        fg="white" if dark_template else "black",
                        insertbackground="white" if dark_template else "black",
                        relief="flat",
                        highlightbackground="#6d6d6d",
                        highlightthickness=1,
                        font=("Terminal", 18),
                        justify="left",
                    )
                    entry.grid(row=index, column=col_index, sticky="nsew")
                    entry.bind("<FocusIn>", lambda _event, r=actual_row, c=actual_col: set_selected(r, c))
                    cells[(actual_row, actual_col)] = entry

            for index in range(max_visible_cols):
                grid_frame.grid_columnconfigure(index, weight=1, minsize=170)
            for index in range(max_visible_rows):
                grid_frame.grid_rowconfigure(index, weight=1, minsize=86)

            set_selected(*state["selected"])

        def shift_rows(delta):
            max_offset = max(0, state["rows"] - max_visible_rows)
            visible_row_offset.set(max(0, min(max_offset, visible_row_offset.get() + delta)))
            redraw_grid()

        def shift_cols(delta):
            max_offset = max(0, state["cols"] - max_visible_cols)
            visible_col_offset.set(max(0, min(max_offset, visible_col_offset.get() + delta)))
            redraw_grid()

        def add_row():
            ensure_size(state["rows"] + 1, None)
            redraw_grid()

        def add_col():
            ensure_size(None, state["cols"] + 1)
            redraw_grid()

        def toggle_edit_pane():
            if edit_pane_host.winfo_ismapped():
                edit_pane_host.grid_remove()
            else:
                edit_pane_host.grid(row=0, column=1, rowspan=3, sticky="ns")

        def apply_text_style(**cfg):
            row, col = state["selected"]
            cell = cells.get((row, col))
            if cell:
                cell.configure(**cfg)

        def set_cell_fill(color):
            row, col = state["selected"]
            cell = cells.get((row, col))
            if cell:
                cell.configure(bg=color, fg="white" if color in {"black", "#111111", "#1eff00"} else "black")

        win.context_actions = [
            (
                "File",
                [
                    ("Save", save_document),
                    ("Save As...", lambda: save_document(True)),
                    ("Open...", open_document),
                    ("Import .xlsx...", import_xlsx),
                    ("New", [("Blank", new_blank_sheet), ("Templates...", open_templates_home)]),
                    ("Share", share_document),
                ],
            ),
            (
                "Edit",
                [
                    ("Quick Actions", [("Cut", lambda: cells[state["selected"]].event_generate("<<Cut>>")), ("Copy", lambda: cells[state["selected"]].event_generate("<<Copy>>")), ("Paste", lambda: cells[state["selected"]].event_generate("<<Paste>>"))]),
                ],
            ),
            (
                "View",
                [
                    ("Window", [("Resize", win.get_resize_menu_items()), ("Minimize", win.minimize)]),
                    ("Toggle Edit Pane", toggle_edit_pane),
                    ("View In New Window", view_in_new_window),
                ],
            ),
            ("Share", share_document),
            ("About Numbers", self.open_numbers_about_window),
        ]

        for draw, callback in (
            (draw_up_icon, lambda: shift_rows(-1)),
            (draw_down_icon, lambda: shift_rows(1)),
            (draw_left_icon, lambda: shift_cols(-1)),
            (draw_right_icon, lambda: shift_cols(1)),
        ):
            button = RetroButton(bottom_nav, width=130, height=72, command=callback, draw=draw)
            button.pack(side="left", fill="y", expand=True)

        sections = [("Insert", True), ("Format", True), ("Quick Actions", True)]
        section_frames = {}

        def toggle_section(name):
            data = section_frames[name]
            data["open"] = not data["open"]
            data["body"].pack_forget()
            data["arrow"].config(text="^" if data["open"] else "v")
            if data["open"]:
                data["body"].pack(fill="x")

        for name, is_open in sections:
            block = tk.Frame(edit_pane, bg="#d4d4d4")
            block.pack(fill="x", pady=1)
            header = tk.Frame(block, bg="#efefef", height=60)
            header.pack(fill="x")
            header.pack_propagate(False)
            tk.Label(header, text=name, bg="#efefef", fg="black", font=("Terminal", 18, "bold")).pack(side="left", padx=16)
            arrow = tk.Button(header, text="^" if is_open else "v", command=lambda n=name: toggle_section(n), bg="#efefef", relief="flat", font=("Terminal", 18, "bold"))
            arrow.pack(side="right", padx=8)
            body_frame = tk.Frame(block, bg="#efefef")
            if is_open:
                body_frame.pack(fill="x")
            section_frames[name] = {"body": body_frame, "arrow": arrow, "open": is_open}

        insert_body = section_frames["Insert"]["body"]
        for label, callback in (("Table", lambda: None), ("Chart", lambda: formula_var.set("=CHART(A1:B4)")), ("Image", lambda: formula_var.set("[Image]"))):
            tk.Button(insert_body, text=label, command=callback, bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)

        format_body = section_frames["Format"]["body"]
        controls = tk.Frame(format_body, bg="#efefef")
        controls.pack(fill="x")
        tk.Button(controls, text="B", command=lambda: apply_text_style(font=("Terminal", 18, "bold")), bg="#f9f9f9", relief="flat", font=("Terminal", 22, "bold")).pack(side="left", fill="x", expand=True, padx=1, pady=1)
        tk.Button(controls, text="/", command=lambda: apply_text_style(font=("Terminal", 18, "italic")), bg="#f9f9f9", relief="flat", font=("Terminal", 22)).pack(side="left", fill="x", expand=True, padx=1, pady=1)
        tk.Button(controls, text="U", command=lambda: apply_text_style(font=("Terminal", 18, "underline")), bg="#f9f9f9", relief="flat", font=("Terminal", 22, "underline")).pack(side="left", fill="x", expand=True, padx=1, pady=1)
        tk.Button(format_body, text="Cell: White", command=lambda: set_cell_fill("white"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="Cell: Green", command=lambda: set_cell_fill("#1eff00"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="Text: Black", command=lambda: apply_text_style(fg="black"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="Border: Full", command=lambda: apply_text_style(highlightthickness=2, highlightbackground="#6d6d6d"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)

        quick_body = section_frames["Quick Actions"]["body"]
        tk.Button(quick_body, text="Cut", command=lambda: cells[state["selected"]].event_generate("<<Cut>>"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Copy", command=lambda: cells[state["selected"]].event_generate("<<Copy>>"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Paste", command=lambda: cells[state["selected"]].event_generate("<<Paste>>"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Add Row", command=add_row, bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Add Column", command=add_col, bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)

        if state["path"] is not None and state["path"].exists():
            load_grid(state["path"])
            add_numbers_recent_path(state["path"])
        else:
            ensure_size(7, 5)
            for row in range(state["rows"]):
                for col in range(state["cols"]):
                    cell_vars.setdefault((row, col), tk.StringVar(value=""))

        redraw_grid()
        formula_entry.focus_set()

    def normalize_neo_destination(self, raw_value, mode="address"):
        text = (raw_value or "").strip()
        if not text:
            return None
        if mode == "search":
            query = urllib.parse.quote_plus(text)
            return f"https://www.bing.com/search?q={query}"
        lowered = text.lower()
        if lowered.startswith(("http://", "https://")):
            return text
        if "." in text and " " not in text:
            return f"https://{text}"
        query = urllib.parse.quote_plus(text)
        return f"https://www.bing.com/search?q={query}"

    def get_neo_page_title(self, url):
        if not url:
            return NEO_HOME_LABEL
        if "bing.com/search" in url:
            parsed = urllib.parse.urlparse(url)
            query = urllib.parse.parse_qs(parsed.query).get("q", [""])[0]
            return f"Bing results for {query}" if query else "Bing Search"
        parsed = urllib.parse.urlparse(url if "://" in url else f"https://{url}")
        host = parsed.netloc or parsed.path
        host = host.replace("www.", "")
        return host or "Web Page"

    def open_neo_web(self):
        win = self.create_window("Neo Web by LucienCO", width=1180, height=720, bg="#f0f0f0", x=36, y=18, app_name="Neo Web")

        state = {
            "history": [],
            "history_index": -1,
            "current_url": "",
            "home_mode": True,
            "favorites": get_neo_favorites(),
        }

        root = win.content
        root.configure(bg="#f0f0f0")

        toolbar = tk.Frame(root, bg="#a5a5a5", height=72)
        toolbar.pack(fill="x")
        toolbar.pack_propagate(False)
        toolbar.columnconfigure(3, weight=1)
        toolbar.columnconfigure(8, weight=1)

        def make_toolbar_button(parent, row, column, draw, command):
            btn = RetroButton(parent, width=70, height=70, command=command, draw=draw)
            btn.grid(row=row, column=column, padx=1, pady=1, sticky="nsew")
            return btn

        address_var = tk.StringVar(value="Type address here")
        search_var = tk.StringVar(value="Type search query here")

        def entry_focus_in_factory(variable, placeholder):
            def handle(_event):
                if variable.get() == placeholder:
                    variable.set("")
            return handle

        def entry_focus_out_factory(variable, placeholder):
            def handle(_event):
                if not variable.get().strip():
                    variable.set(placeholder)
            return handle

        title_bar = tk.Frame(toolbar, bg="#1400ff", height=34)
        title_bar.grid(row=0, column=2, columnspan=7, sticky="nsew")
        title_bar.grid_propagate(False)
        tk.Label(title_bar, text="Neo Web by LucienCO", bg="#1400ff", fg="white", font=("Terminal", 16, "bold")).pack(expand=True)

        address_bar = tk.Frame(toolbar, bg="#1400ff", height=34)
        address_bar.grid(row=1, column=3, columnspan=6, sticky="nsew")
        address_bar.grid_propagate(False)

        address_entry = tk.Entry(
            address_bar,
            textvariable=address_var,
            relief="flat",
            bd=0,
            bg="#1400ff",
            fg="white",
            insertbackground="white",
            font=("Terminal", 13, "bold"),
        )
        address_entry.pack(fill="both", expand=True, padx=12, pady=5)
        address_entry.bind("<FocusIn>", entry_focus_in_factory(address_var, "Type address here"))
        address_entry.bind("<FocusOut>", entry_focus_out_factory(address_var, "Type address here"))

        content = tk.Frame(root, bg="#f7f7f7")
        content.pack(fill="both", expand=True)

        page_header = tk.Frame(content, bg="#f3f3f3", height=54)
        page_body = tk.Frame(content, bg="white")

        home_view = tk.Frame(content, bg="white")

        status_var = tk.StringVar(value="Internet: yes")
        footer = tk.Frame(root, bg="#a5a5a5", height=42)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)
        footer.columnconfigure(0, weight=1)
        footer.columnconfigure(1, weight=0)
        tk.Label(footer, textvariable=status_var, bg="#a5a5a5", fg="black", font=("Terminal", 10, "bold")).grid(row=0, column=1, padx=14, sticky="e")

        page_title_var = tk.StringVar(value=NEO_HOME_LABEL)
        page_url_var = tk.StringVar(value=NEO_HOME_TEXT)
        page_note_var = tk.StringVar(value="Type an address or search term, then Neo Web can open the page in your default browser.")

        tk.Label(page_header, textvariable=page_title_var, bg="#f3f3f3", fg="black", font=("Terminal", 15, "bold")).pack(anchor="w", padx=18, pady=(8, 0))
        tk.Label(page_header, textvariable=page_url_var, bg="#f3f3f3", fg="#707070", font=("Terminal", 10)).pack(anchor="w", padx=18, pady=(2, 6))

        page_canvas = tk.Canvas(page_body, bg="white", highlightthickness=0)
        page_canvas.pack(fill="both", expand=True)

        recent_tabs_frame = tk.Frame(home_view, bg="white")
        favorites_frame = tk.Frame(home_view, bg="white")

        def draw_back_icon(canvas, w, h):
            canvas.create_polygon(w * 0.72, h * 0.18, w * 0.3, h * 0.5, w * 0.72, h * 0.82, fill="#f4f4f4", outline="#6d6d6d", width=2)
            canvas.create_rectangle(w * 0.24, h * 0.43, w * 0.7, h * 0.57, fill="#f4f4f4", outline="#6d6d6d", width=2)

        def draw_forward_icon(canvas, w, h):
            canvas.create_polygon(w * 0.28, h * 0.18, w * 0.7, h * 0.5, w * 0.28, h * 0.82, fill="#f4f4f4", outline="#6d6d6d", width=2)
            canvas.create_rectangle(w * 0.3, h * 0.43, w * 0.76, h * 0.57, fill="#f4f4f4", outline="#6d6d6d", width=2)

        def draw_reload_icon(canvas, w, h):
            canvas.create_arc(w * 0.18, h * 0.22, w * 0.82, h * 0.78, start=45, extent=250, style="arc", outline="#f4f4f4", width=7)
            canvas.create_polygon(w * 0.63, h * 0.17, w * 0.82, h * 0.28, w * 0.7, h * 0.45, fill="#f4f4f4", outline="#6d6d6d", width=2)

        def draw_star_icon(canvas, w, h):
            points = [w * 0.5, h * 0.12, w * 0.62, h * 0.38, w * 0.9, h * 0.4, w * 0.68, h * 0.58, w * 0.76, h * 0.86, w * 0.5, h * 0.7, w * 0.24, h * 0.86, w * 0.32, h * 0.58, w * 0.1, h * 0.4, w * 0.38, h * 0.38]
            canvas.create_polygon(points, fill="#f4f4f4", outline="#6d6d6d", width=2)

        def draw_home_icon(canvas, w, h):
            canvas.create_polygon(w * 0.18, h * 0.42, w * 0.5, h * 0.12, w * 0.82, h * 0.42, w * 0.82, h * 0.82, w * 0.18, h * 0.82, fill="#f4f4f4", outline="#6d6d6d", width=2)
            canvas.create_rectangle(w * 0.4, h * 0.58, w * 0.6, h * 0.82, fill="#a5a5a5", outline="#6d6d6d", width=2)

        def draw_help_icon(canvas, w, h):
            canvas.create_text(w * 0.5, h * 0.46, text="?", fill="#f4f4f4", font=("Terminal", 30, "bold"))
            canvas.create_rectangle(w * 0.45, h * 0.72, w * 0.55, h * 0.8, fill="#f4f4f4", outline="#f4f4f4")

        def draw_arrow_icon(canvas, w, h):
            canvas.create_polygon(w * 0.32, h * 0.18, w * 0.72, h * 0.5, w * 0.32, h * 0.82, fill="#f4f4f4", outline="#6d6d6d", width=2)
            canvas.create_rectangle(w * 0.18, h * 0.43, w * 0.56, h * 0.57, fill="#f4f4f4", outline="#6d6d6d", width=2)

        def sync_nav_buttons():
            back_btn.configure(state=tk.NORMAL if state["history_index"] > 0 else tk.DISABLED)
            forward_btn.configure(state=tk.NORMAL if 0 <= state["history_index"] < len(state["history"]) - 1 else tk.DISABLED)

        def open_external_page():
            if state["current_url"]:
                webbrowser.open(state["current_url"])

        def render_page():
            home_view.pack_forget()
            page_header.pack(fill="x")
            page_body.pack(fill="both", expand=True)
            page_canvas.delete("all")
            width = max(700, page_canvas.winfo_width() or 700)
            height = max(420, page_canvas.winfo_height() or 420)
            page_canvas.create_rectangle(0, 0, width, height, fill="white", outline="white")
            page_canvas.create_text(width / 2, 76, text=page_title_var.get(), fill="black", font=("Terminal", 24, "bold"))
            page_canvas.create_text(width / 2, 132, text=page_url_var.get(), fill="#666666", font=("Terminal", 14))
            page_canvas.create_rectangle(width * 0.17, 170, width * 0.83, 330, fill="#f6f6f6", outline="#d6d6d6", width=2)
            page_canvas.create_text(width / 2, 208, text="Neo Web Preview", fill="#1400ff", font=("Terminal", 20, "bold"))
            page_canvas.create_text(width / 2, 250, text=page_note_var.get(), fill="black", font=("Terminal", 14), width=width * 0.56)
            page_canvas.create_text(width / 2, 298, text="Pages open in your default browser while Neo keeps the retro shell experience inside BruhOS.", fill="#707070", font=("Terminal", 12), width=width * 0.56)
            actions = tk.Frame(page_canvas, bg="#f6f6f6")
            tk.Button(actions, text="OPEN PAGE", command=open_external_page, bg="#d8d8d8", font=("Terminal", 12)).pack(side="left", padx=6)
            tk.Button(actions, text="HOME", command=lambda: go_home(add_current_to_recents=True), bg="#d8d8d8", font=("Terminal", 12)).pack(side="left", padx=6)
            tk.Button(actions, text="FAVORITE", command=lambda: toggle_favorite(state["current_url"]), bg="#d8d8d8", font=("Terminal", 12)).pack(side="left", padx=6)
            page_canvas.create_window(width / 2, 368, window=actions)
            state["home_mode"] = False
            sync_nav_buttons()

        def refresh_home_view():
            for widget in recent_tabs_frame.winfo_children():
                widget.destroy()
            for widget in favorites_frame.winfo_children():
                widget.destroy()

            tk.Label(home_view, text="Pick up where you left off", bg="white", fg="black", font=("Terminal", 20, "bold")).pack(pady=(28, 18))

            search_bar = tk.Frame(home_view, bg="#d0d0d0")
            search_bar.pack(fill="x", padx=48, pady=(0, 28))
            search_bar.columnconfigure(2, weight=1)

            logo = tk.Label(search_bar, text="bing", bg="#a5a5a5", fg="#0078d7", font=("Segoe UI", 22))
            logo.grid(row=0, column=0, sticky="nsew", ipadx=8, ipady=2)
            make_toolbar_button(search_bar, 0, 1, draw_arrow_icon, lambda: submit_search())
            search_entry = tk.Entry(
                search_bar,
                textvariable=search_var,
                relief="flat",
                bd=0,
                bg="#f2f2f2",
                fg="black",
                insertbackground="black",
                font=("Terminal", 13, "italic"),
            )
            search_entry.grid(row=0, column=2, sticky="nsew", ipadx=10, ipady=8)
            search_entry.bind("<Return>", lambda _event: submit_search())
            search_entry.bind("<FocusIn>", entry_focus_in_factory(search_var, "Type search query here"))
            search_entry.bind("<FocusOut>", entry_focus_out_factory(search_var, "Type search query here"))
            home_view.after(10, search_entry.lift)
            make_toolbar_button(search_bar, 0, 3, draw_arrow_icon, lambda: submit_search())

            tk.Label(home_view, text="Recently closed tabs", bg="white", fg="#777777", font=("Terminal", 12, "bold")).pack()
            recent_tabs_frame.pack(fill="x", padx=64, pady=(12, 20))

            recents = get_neo_recent_tabs()
            if not recents:
                tk.Label(recent_tabs_frame, text="No recently closed tabs", bg="white", fg="#8a8a8a", font=("Terminal", 24)).pack()
            else:
                for url in recents[:5]:
                    row = tk.Button(
                        recent_tabs_frame,
                        text=self.get_neo_page_title(url),
                        command=lambda u=url: navigate_to(u, add_history=True, external=False),
                        anchor="w",
                        bg="#efefef",
                        relief="flat",
                        font=("Terminal", 12),
                    )
                    row.pack(fill="x", pady=2)

            tk.Label(home_view, text="Favorites", bg="white", fg="#777777", font=("Terminal", 12, "bold")).pack()
            favorites_frame.pack(fill="x", padx=64, pady=(12, 18))
            if not state["favorites"]:
                tk.Label(favorites_frame, text="No favorites yet", bg="white", fg="#8a8a8a", font=("Terminal", 20)).pack()
            else:
                for url in state["favorites"][:5]:
                    tk.Button(
                        favorites_frame,
                        text=self.get_neo_page_title(url),
                        command=lambda u=url: navigate_to(u, add_history=True, external=False),
                        anchor="w",
                        bg="#efefef",
                        relief="flat",
                        font=("Terminal", 12),
                    ).pack(fill="x", pady=2)

        def show_home():
            page_header.pack_forget()
            page_body.pack_forget()
            for widget in home_view.winfo_children():
                widget.destroy()
            refresh_home_view()
            home_view.pack(fill="both", expand=True)
            state["home_mode"] = True
            page_title_var.set(NEO_HOME_LABEL)
            page_url_var.set(NEO_HOME_TEXT)
            page_note_var.set("Search with Bing or type an address above.")
            sync_nav_buttons()

        def navigate_to(raw_value, add_history=True, external=True, mode="address"):
            url = self.normalize_neo_destination(raw_value, mode=mode)
            if url is None:
                return
            if add_history:
                state["history"] = state["history"][: state["history_index"] + 1]
                state["history"].append(url)
                state["history_index"] = len(state["history"]) - 1
            state["current_url"] = url
            address_var.set(url)
            page_title_var.set(self.get_neo_page_title(url))
            page_url_var.set(url)
            if "bing.com/search" in url:
                query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query).get("q", [""])[0]
                page_note_var.set(f"Searching Bing for '{query}'.")
            else:
                page_note_var.set(f"Ready to visit {url}.")
            render_page()
            if external:
                webbrowser.open(url)
                status_var.set("Internet: yes | Opened in default browser")
            else:
                status_var.set("Internet: yes | Preview ready")

        def go_back():
            if state["history_index"] <= 0:
                return
            state["history_index"] -= 1
            navigate_to(state["history"][state["history_index"]], add_history=False, external=False)

        def go_forward():
            if state["history_index"] >= len(state["history"]) - 1:
                return
            state["history_index"] += 1
            navigate_to(state["history"][state["history_index"]], add_history=False, external=False)

        def reload_page():
            if state["current_url"]:
                navigate_to(state["current_url"], add_history=False, external=True)

        def go_home(add_current_to_recents=False):
            if add_current_to_recents and state["current_url"]:
                add_neo_recent_tab(state["current_url"])
            status_var.set("Internet: yes")
            show_home()

        def toggle_favorite(url=None):
            target = url or state["current_url"]
            if not target:
                return
            favorites = list(state["favorites"])
            if target in favorites:
                favorites = [item for item in favorites if item != target]
                status_var.set("Internet: yes | Removed favorite")
            else:
                favorites.insert(0, target)
                status_var.set("Internet: yes | Added favorite")
            state["favorites"] = favorites[:20]
            set_neo_favorites(state["favorites"])
            if state["home_mode"]:
                show_home()

        def show_help():
            messagebox.showinfo(
                "Neo Web Help",
                (
                    "Neo Web by LucienCO\n\n"
                    "Type a full address above or use the Bing search box on the home screen.\n"
                    "Back and Forward move through Neo history.\n"
                    "Reload reopens the current page in your default browser.\n"
                    "Star saves the current page to Favorites.\n"
                    "Home returns to the Neo start page and stores the current page in Recently closed tabs."
                ),
            )

        def submit_address():
            value = address_var.get().strip()
            if value == "Type address here":
                return
            navigate_to(value, add_history=True, external=True, mode="address")

        def submit_search():
            value = search_var.get().strip()
            if value == "Type search query here":
                return
            navigate_to(value, add_history=True, external=True, mode="search")

        back_btn = make_toolbar_button(toolbar, 1, 0, draw_back_icon, go_back)
        forward_btn = make_toolbar_button(toolbar, 1, 1, draw_forward_icon, go_forward)
        reload_btn = make_toolbar_button(toolbar, 1, 2, draw_reload_icon, reload_page)
        make_toolbar_button(toolbar, 1, 9, draw_star_icon, lambda: toggle_favorite())
        make_toolbar_button(toolbar, 1, 10, draw_home_icon, lambda: go_home(add_current_to_recents=True))
        make_toolbar_button(toolbar, 1, 11, draw_help_icon, show_help)

        address_entry.bind("<Return>", lambda _event: submit_address())

        go_button_host = tk.Frame(toolbar, bg="#a5a5a5")
        go_button_host.grid(row=1, column=8, sticky="nsew")
        make_toolbar_button(go_button_host, 0, 0, draw_arrow_icon, submit_address)

        show_home()

    def open_pages(self, initial_mode="templates"):
        win = self.create_window("Apple Pages", width=1020, height=660, bg="#d4d4d4", x=70, y=28)
        state = {
            "mode": initial_mode,
            "current_folder": USER_DATA_DIR,
            "banner_visible": True,
            "tree_rows": {},
        }

        root = win.content
        root.columnconfigure(0, weight=0)
        root.columnconfigure(1, weight=1)
        root.rowconfigure(0, weight=1)

        left = tk.Frame(root, bg="#d4d4d4", width=430)
        left.grid(row=0, column=0, sticky="nsew")
        left.grid_propagate(False)

        right = tk.Frame(root, bg="white")
        right.grid(row=0, column=1, sticky="nsew")
        right.rowconfigure(1, weight=1)
        right.columnconfigure(0, weight=1)

        mode_buttons = {}
        tree_container = tk.Frame(left, bg="#d4d4d4")
        tree_container.pack(fill="both", expand=True, padx=18, pady=18)

        def draw_card_icon(canvas, kind):
            canvas.delete("all")
            if kind == "blank_dark":
                canvas.create_polygon(26, 10, 78, 10, 78, 62, 62, 76, 26, 76, fill="#000000", outline="#555555", width=2)
                canvas.create_polygon(62, 62, 78, 62, 62, 76, fill="#111111", outline="#555555", width=2)
                return
            if kind == "essay":
                canvas.image = self.get_file_icon("text_file", size="small")
                canvas.create_image(52, 42, image=canvas.image)
                canvas.create_line(30, 24, 66, 24, fill="#6d6d6d", width=2)
                canvas.create_line(30, 34, 62, 34, fill="#377dff", width=2)
                canvas.create_line(42, 44, 58, 44, fill="#6d6d6d", width=2)
                for y in (52, 58, 64):
                    canvas.create_line(28, y, 72, y, fill="#6d6d6d", width=2)
                return
            if kind == "photo_report":
                canvas.image = self.get_file_icon("text_file", size="small")
                canvas.create_image(52, 42, image=canvas.image)
                canvas.create_line(28, 18, 74, 18, fill="#377dff", width=2)
                canvas.create_line(28, 24, 62, 24, fill="#6d6d6d", width=2)
                canvas.create_rectangle(30, 30, 72, 64, fill="#9ac57e", outline="")
                return
            canvas.image = self.get_file_icon("text_file", size="small")
            canvas.create_image(52, 42, image=canvas.image)

        def open_pages_about():
            about = self.create_window("About Pages", width=420, height=260, bg="#f5f5f5", x=170, y=88)
            tk.Label(about.content, text="Apple Pages", bg="#f5f5f5", fg="black", font=("Terminal", 20, "bold")).pack(
                anchor="w",
                padx=14,
                pady=(14, 8),
            )
            tk.Label(
                about.content,
                text=(
                    "BruhOS Pages Preview\n\n"
                    "Create documents, open .txt and .docx files,\n"
                    "and browse templates, recent work, and C: documents.\n"
                    "This build currently includes the Pages home screen."
                ),
                bg="#f5f5f5",
                fg="black",
                justify="left",
                font=("Terminal", 11),
            ).pack(anchor="w", padx=14)

        def open_creator_studio_info():
            messagebox.showinfo(
                "Creator Studio",
                "Apple Creator Studio is not available yet in BruhOS.\nThis banner is here as a preview.",
            )

        def open_pages_document(path=None, template_name=None):
            if path is not None:
                add_pages_recent_path(path)
                self.open_pages_editor(filepath=path)
                return

            target_name = template_name or "Untitled"
            safe_name = f"{target_name}.docx"
            target = USER_DATA_DIR / safe_name
            counter = 2
            while target.exists():
                target = USER_DATA_DIR / f"{target_name} {counter}.docx"
                counter += 1
            starter = ""
            if template_name == "Essay":
                starter = "Essay Title\n\nIntroduction\n\nBody Paragraph 1\n\nConclusion\n"
            elif template_name == "Photo Report":
                starter = "Photo Report\n\nSummary\n\nImage Notes\n\nConclusion\n"
            elif template_name == "Blank (dark)":
                starter = "Dark document template\n"
            target.write_text(starter, encoding="utf-8")
            add_pages_recent_path(target)
            self.open_pages_editor(filepath=target, dark_template=(template_name == "Blank (dark)"))

        nav = tk.Frame(tree_container, bg="#d0d0d0")
        nav.pack(fill="x")

        def set_mode(mode):
            state["mode"] = mode
            refresh_left_tree()
            refresh_right_panel()

        for label, mode in (("Templates", "templates"), ("Recent", "recent"), ("C:", "c")):
            button = tk.Button(
                nav,
                text=label,
                command=lambda m=mode: set_mode(m),
                anchor="w",
                bg="#ffa31a" if mode == "templates" else "#ececec",
                fg="white" if mode == "templates" else "black",
                relief="flat",
                font=("Terminal", 22),
                padx=18,
                pady=14,
            )
            button.pack(fill="x", pady=1)
            mode_buttons[mode] = button

        left_tree = tk.Frame(tree_container, bg="#d0d0d0")
        left_tree.pack(fill="both", expand=True, pady=(0, 12))

        about_button = tk.Button(
            left,
            text="About Pages",
            command=open_pages_about,
            anchor="w",
            bg="#ececec",
            relief="flat",
            font=("Terminal", 20),
            padx=18,
            pady=14,
        )
        about_button.pack(fill="x", padx=18, pady=(0, 18))

        banner_frame = tk.Frame(right, bg="#ffa31a", height=78)
        content_frame = tk.Frame(right, bg="white")
        content_frame.grid(row=1, column=0, sticky="nsew")

        banner_close = RetroButton(
            banner_frame,
            width=58,
            height=78,
            command=lambda: dismiss_banner(),
            draw=win.draw_close_icon,
        )
        banner_more = RetroButton(
            banner_frame,
            width=58,
            height=78,
            command=open_creator_studio_info,
            draw=lambda canvas, w, h: canvas.create_polygon(
                w * 0.25, h * 0.2, w * 0.75, h * 0.5, w * 0.25, h * 0.8, fill="#f4f4f4", outline="#6d6d6d", width=2
            ),
        )
        banner_label = tk.Label(banner_frame, text="Try Creator Studio", bg="#ffa31a", fg="white", font=("Terminal", 24, "bold"))

        def dismiss_banner():
            state["banner_visible"] = False
            refresh_right_panel()

        def pages_c_children(folder):
            try:
                children = [
                    child for child in sorted(folder.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
                    if child.is_dir() or child.suffix.lower() in {".txt", ".docx"}
                ]
            except FileNotFoundError:
                return []
            return children

        def build_c_tree(folder, depth=0):
            for child in pages_c_children(folder):
                if not child.is_dir():
                    continue
                row = tk.Frame(left_tree, bg="#ececec", height=56, highlightthickness=2, highlightbackground="#f8f8f8")
                row.pack(fill="x", pady=1)
                row.pack_propagate(False)
                inner = tk.Frame(row, bg="#ececec")
                inner.pack(fill="both", expand=True, padx=6)
                tk.Frame(inner, bg="#ececec", width=18 * depth).pack(side="left")
                tk.Label(inner, text="-" if child == USER_DATA_DIR else " ", bg="#000000", fg="white", width=2, font=("Terminal", 17, "bold")).pack(
                    side="left",
                    padx=(0, 8),
                    pady=5,
                )
                label = tk.Label(inner, text=child.name, bg="#ececec", fg="black", anchor="w", font=("Terminal", 18))
                label.pack(side="left", fill="x", expand=True)
                for widget in (row, inner, label):
                    widget.bind("<Button-1>", lambda event, p=child: open_c_folder(p))
                state["tree_rows"][child] = row
                build_c_tree(child, depth + 1)

        def open_c_folder(path):
            state["current_folder"] = path
            state["mode"] = "c"
            refresh_left_tree()
            refresh_right_panel()

        def refresh_left_tree():
            for mode, button in mode_buttons.items():
                active = mode == state["mode"]
                button.configure(bg="#ffa31a" if active else "#ececec", fg="white" if active else "black")

            for widget in left_tree.winfo_children():
                widget.destroy()
            state["tree_rows"].clear()

            if state["mode"] == "c":
                root_row = tk.Frame(left_tree, bg="#ececec", height=56, highlightthickness=2, highlightbackground="#f8f8f8")
                root_row.pack(fill="x", pady=1)
                root_row.pack_propagate(False)
                inner = tk.Frame(root_row, bg="#ececec")
                inner.pack(fill="both", expand=True, padx=6)
                tk.Label(inner, text="-", bg="#000000", fg="white", width=2, font=("Terminal", 17, "bold")).pack(side="left", padx=(0, 8), pady=5)
                label = tk.Label(inner, text="C:", bg="#ececec", fg="black", anchor="w", font=("Terminal", 18))
                label.pack(side="left", fill="x", expand=True)
                for widget in (root_row, inner, label):
                    widget.bind("<Button-1>", lambda event: open_c_folder(USER_DATA_DIR))
                state["tree_rows"][USER_DATA_DIR] = root_row
                build_c_tree(USER_DATA_DIR, depth=1)

                for path, row in state["tree_rows"].items():
                    active = path == state["current_folder"]
                    color = "#ffa31a" if active else "#ececec"
                    text = "white" if active else "black"
                    for widget in row.winfo_children():
                        widget.configure(bg=color)
                        for child in widget.winfo_children():
                            if isinstance(child, tk.Label) and child.cget("bg") != "#000000":
                                child.configure(bg=color, fg=text)
                            elif isinstance(child, tk.Frame):
                                child.configure(bg=color)

        def add_card(grid, index, title, kind, callback):
            row = index // 2
            col = index % 2
            card = tk.Frame(grid, bg="white", width=260, height=220)
            card.grid(row=row, column=col, padx=36, pady=26, sticky="nw")
            card.grid_propagate(False)
            canvas = tk.Canvas(card, width=140, height=112, bg="white", highlightthickness=0)
            canvas.pack(pady=(10, 10))
            draw_card_icon(canvas, kind)
            label = tk.Label(card, text=title, bg="white", fg="black", font=("Terminal", 18), justify="center")
            label.pack()
            for widget in (card, canvas, label):
                widget.bind("<Double-Button-1>", lambda event: callback())

        def refresh_right_panel():
            for widget in content_frame.winfo_children():
                widget.destroy()
            if state["banner_visible"]:
                banner_frame.grid(row=0, column=0, sticky="ew")
                banner_frame.grid_propagate(False)
                banner_frame.columnconfigure(1, weight=1)
                banner_close.grid(row=0, column=0, sticky="nsw")
                banner_label.grid(row=0, column=1, sticky="nsew")
                banner_more.grid(row=0, column=2, sticky="nse")
            else:
                banner_frame.grid_forget()

            grid = tk.Frame(content_frame, bg="white")
            grid.pack(fill="both", expand=True, padx=40, pady=24)

            if state["mode"] == "templates":
                templates = [
                    ("Blank", "blank", lambda: open_pages_document(template_name="Blank")),
                    ("Blank (dark)", "blank_dark", lambda: open_pages_document(template_name="Blank (dark)")),
                    ("Essay", "essay", lambda: open_pages_document(template_name="Essay")),
                    ("Photo Report", "photo_report", lambda: open_pages_document(template_name="Photo Report")),
                ]
                for index, (title, kind, callback) in enumerate(templates):
                    add_card(grid, index, title, kind, callback)
                return

            if state["mode"] == "recent":
                recents = get_pages_recent_paths()
                if not recents:
                    tk.Label(grid, text="No recent Pages documents yet.", bg="white", fg="black", font=("Terminal", 16)).pack(anchor="nw")
                    return
                for index, path in enumerate(recents[:8]):
                    kind = "blank" if path.suffix.lower() == ".txt" else "essay"
                    add_card(grid, index, path.name, kind, lambda p=path: open_pages_document(path=p))
                return

            entries = pages_c_children(state["current_folder"])
            if not entries:
                tk.Label(grid, text="No folders or Pages-ready files here.", bg="white", fg="black", font=("Terminal", 16)).pack(anchor="nw")
                return
            for index, entry in enumerate(entries[:12]):
                if entry.is_dir():
                    kind = "blank"
                    callback = lambda p=entry: open_c_folder(p)
                else:
                    kind = "essay" if entry.suffix.lower() == ".docx" else "blank"
                    callback = lambda p=entry: open_pages_document(path=p)
                add_card(grid, index, entry.name, kind, callback)

        refresh_left_tree()
        refresh_right_panel()

    def open_pages_about_window(self):
        about = self.create_window("About Pages", width=420, height=260, bg="#f5f5f5", x=170, y=88)
        tk.Label(about.content, text="Apple Pages", bg="#f5f5f5", fg="black", font=("Terminal", 20, "bold")).pack(
            anchor="w",
            padx=14,
            pady=(14, 8),
        )
        tk.Label(
            about.content,
            text=(
                "BruhOS Pages Preview\n\n"
                "Create documents, open .txt and .docx files,\n"
                "and browse templates, recent work, and C: documents.\n"
                "This build currently includes the Pages home screen and editor."
            ),
            bg="#f5f5f5",
            fg="black",
            justify="left",
            font=("Terminal", 11),
        ).pack(anchor="w", padx=14)

    def open_pages_editor(self, filepath=None, dark_template=False):
        file_path = Path(filepath) if filepath else None
        title_name = file_path.name if file_path else "Untitled.docx"
        win = self.create_window(f"{title_name} - Apple Pages", width=1040, height=680, bg="#d4d4d4", x=60, y=24)

        root = win.content
        root.rowconfigure(0, weight=1)
        root.columnconfigure(0, weight=1)

        state = {
            "path": file_path,
            "edit_pane_visible": True,
            "dark_template": dark_template,
        }

        body = tk.Frame(root, bg="#d4d4d4")
        body.grid(row=0, column=0, sticky="nsew")
        body.rowconfigure(0, weight=1)
        body.columnconfigure(1, weight=1)

        page_strip = tk.Frame(body, bg="#d4d4d4", width=120)
        page_strip.grid(row=0, column=0, sticky="ns")
        page_strip.grid_propagate(False)

        document_host = tk.Frame(body, bg="#ffffff")
        document_host.grid(row=0, column=1, sticky="nsew")
        document_host.rowconfigure(0, weight=1)
        document_host.columnconfigure(0, weight=1)

        edit_pane_host = tk.Frame(body, bg="#d4d4d4", width=340)
        edit_pane_host.grid(row=0, column=2, sticky="ns")
        edit_pane_host.grid_propagate(False)
        edit_pane_host.rowconfigure(0, weight=1)
        edit_pane_host.columnconfigure(0, weight=1)

        edit_canvas = tk.Canvas(edit_pane_host, bg="#d4d4d4", highlightthickness=0, width=340)
        edit_scroll = tk.Scrollbar(edit_pane_host, orient="vertical", command=edit_canvas.yview)
        edit_pane = tk.Frame(edit_canvas, bg="#d4d4d4", width=322)
        edit_pane.bind("<Configure>", lambda event: edit_canvas.configure(scrollregion=edit_canvas.bbox("all")))
        edit_window_id = edit_canvas.create_window((0, 0), anchor="nw", window=edit_pane)
        edit_canvas.bind("<Configure>", lambda event: edit_canvas.itemconfigure(edit_window_id, width=event.width))
        edit_canvas.configure(yscrollcommand=edit_scroll.set)
        edit_canvas.grid(row=0, column=0, sticky="nsew")
        edit_scroll.grid(row=0, column=1, sticky="ns")

        page_box_holder = tk.Frame(page_strip, bg="#d4d4d4")
        page_box_holder.pack(fill="y", padx=16, pady=22)
        page_boxes = []
        for value in ("1", "2", "3"):
            box = tk.Label(
                page_box_holder,
                text=value,
                width=3,
                bg="#efefef",
                fg="black",
                font=("Terminal", 24),
                relief="flat",
                pady=10,
            )
            box.pack(fill="x", pady=1)
            page_boxes.append(box)
        current_page = {"index": 0}

        def highlight_page(index):
            index = max(0, min(index, len(page_boxes) - 1))
            for item_index, box in enumerate(page_boxes):
                active = item_index == index
                box.configure(bg="#ffa31a" if active else "#efefef", fg="white" if active else "black")
            current_page["index"] = index

        highlight_page(0)

        text_bg = "#101010" if dark_template else "#ffffff"
        text_fg = "#f5f5f5" if dark_template else "#000000"
        text = tk.Text(
            document_host,
            wrap="word",
            undo=True,
            font=("Terminal", 16),
            bg=text_bg,
            fg=text_fg,
            insertbackground=text_fg,
            relief="flat",
            padx=28,
            pady=24,
        )
        text.grid(row=0, column=0, sticky="nsew", padx=(24, 24), pady=18)

        def load_file(path):
            text.delete("1.0", tk.END)
            text.insert("1.0", path.read_text(encoding="utf-8", errors="replace"))
            state["path"] = path
            win.title = f"{path.name} - Apple Pages"
            win.title_label.config(text=win.title)

        def save_document(save_as=False):
            target = state["path"]
            if save_as or target is None:
                chosen = filedialog.asksaveasfilename(
                    initialdir=str(USER_DATA_DIR),
                    defaultextension=".docx",
                    filetypes=[("Word documents", "*.docx"), ("Text files", "*.txt"), ("All files", "*.*")],
                )
                if not chosen:
                    return
                target = Path(chosen)
                state["path"] = target
            target.write_text(text.get("1.0", tk.END), encoding="utf-8")
            add_pages_recent_path(target)
            win.title = f"{target.name} - Apple Pages"
            win.title_label.config(text=win.title)
            messagebox.showinfo("Pages", f"Saved:\n{target}")

        def new_blank_document():
            target = USER_DATA_DIR / "Untitled.docx"
            counter = 2
            while target.exists():
                target = USER_DATA_DIR / f"Untitled {counter}.docx"
                counter += 1
            target.write_text("", encoding="utf-8")
            add_pages_recent_path(target)
            self.open_pages_editor(filepath=target)

        def open_templates_home():
            self.open_pages(initial_mode="templates")

        def open_document():
            chosen = filedialog.askopenfilename(
                initialdir=str(USER_DATA_DIR),
                filetypes=[("Pages docs", "*.docx *.txt"), ("All files", "*.*")],
            )
            if chosen:
                self.open_pages_editor(filepath=Path(chosen))

        def import_docx():
            chosen = filedialog.askopenfilename(
                initialdir=str(USER_DATA_DIR),
                filetypes=[("Word documents", "*.docx"), ("All files", "*.*")],
            )
            if chosen:
                self.open_pages_editor(filepath=Path(chosen))

        def share_document():
            messagebox.showinfo(
                "Share",
                "Sharing requires a developer Apple ID and internet-enabled Apple services.\nThis feature is not available yet.",
            )

        def toggle_edit_pane():
            state["edit_pane_visible"] = not state["edit_pane_visible"]
            if state["edit_pane_visible"]:
                edit_pane_host.grid(row=0, column=2, sticky="ns")
            else:
                edit_pane_host.grid_remove()

        def view_in_new_window():
            save_document()
            if state["path"] is not None:
                self.open_pages_editor(filepath=state["path"])

        def insert_text(snippet):
            text.insert(tk.INSERT, snippet)

        def set_alignment(mode):
            justify_map = {"left": "left", "center": "center", "right": "right"}
            text.tag_configure("align_block", justify=justify_map[mode])
            text.tag_add("align_block", "insert linestart", "insert lineend")

        def apply_format(tag_name, **cfg):
            text.tag_configure(tag_name, **cfg)
            try:
                start = text.index(tk.SEL_FIRST)
                end = text.index(tk.SEL_LAST)
            except tk.TclError:
                start = "insert linestart"
                end = "insert lineend"
            text.tag_add(tag_name, start, end)

        win.context_actions = [
            (
                "File",
                [
                    ("Save", save_document),
                    ("Save As...", lambda: save_document(True)),
                    ("Open...", open_document),
                    ("Import .docx...", import_docx),
                    (
                        "New",
                        [
                            ("Blank", new_blank_document),
                            ("Templates...", open_templates_home),
                        ],
                    ),
                    ("Share", share_document),
                ],
            ),
            (
                "Edit",
                [
                    (
                        "Quick Actions",
                        [
                            ("Cut", lambda: text.event_generate("<<Cut>>")),
                            ("Copy", lambda: text.event_generate("<<Copy>>")),
                            ("Paste", lambda: text.event_generate("<<Paste>>")),
                        ],
                    ),
                    ("Insert", lambda: insert_text("\n[Inserted content]\n")),
                ],
            ),
            (
                "View",
                [
                    (
                        "Window",
                        [
                            ("Resize", win.get_resize_menu_items()),
                            ("Minimize", win.minimize),
                        ],
                    ),
                    ("Toggle Edit Pane", toggle_edit_pane),
                    ("View In New Window", view_in_new_window),
                ],
            ),
            ("Share", share_document),
            ("About Pages", self.open_pages_about_window),
        ]

        sections = [("Insert", True), ("Format", True), ("Quick Actions", True)]
        section_frames = {}

        def toggle_section(name):
            data = section_frames[name]
            data["open"] = not data["open"]
            data["body"].pack_forget()
            data["arrow"].config(text="^" if data["open"] else "v")
            if data["open"]:
                data["body"].pack(fill="x")

        for name, is_open in sections:
            block = tk.Frame(edit_pane, bg="#d4d4d4")
            block.pack(fill="x", pady=1)
            header = tk.Frame(block, bg="#efefef", height=60)
            header.pack(fill="x")
            header.pack_propagate(False)
            tk.Label(header, text=name, bg="#efefef", fg="black", font=("Terminal", 18, "bold")).pack(side="left", padx=16)
            arrow = tk.Button(header, text="^" if is_open else "v", command=lambda n=name: toggle_section(n), bg="#efefef", relief="flat", font=("Terminal", 18, "bold"))
            arrow.pack(side="right", padx=8)
            body_frame = tk.Frame(block, bg="#efefef")
            if is_open:
                body_frame.pack(fill="x")
            section_frames[name] = {"body": body_frame, "arrow": arrow, "open": is_open}

        insert_body = section_frames["Insert"]["body"]
        for label, snippet in (("Table", "\n[Table]\n"), ("Chart", "\n[Chart]\n"), ("Image", "\n[Image]\n"), ("Page Break", "\n\n--- Page Break ---\n\n")):
            tk.Button(insert_body, text=label, command=lambda s=snippet: insert_text(s), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(
                fill="x",
                padx=2,
                pady=1,
            )

        format_body = section_frames["Format"]["body"]
        controls = tk.Frame(format_body, bg="#efefef")
        controls.pack(fill="x")
        tk.Button(controls, text="B", command=lambda: apply_format("bold", font=("Terminal", 16, "bold")), bg="#f9f9f9", relief="flat", font=("Terminal", 22, "bold")).pack(side="left", fill="x", expand=True, padx=1, pady=1)
        tk.Button(controls, text="/", command=lambda: apply_format("italic", font=("Terminal", 16, "italic")), bg="#f9f9f9", relief="flat", font=("Terminal", 22)).pack(side="left", fill="x", expand=True, padx=1, pady=1)
        tk.Button(controls, text="U", command=lambda: apply_format("underline", underline=1), bg="#f9f9f9", relief="flat", font=("Terminal", 22, "underline")).pack(side="left", fill="x", expand=True, padx=1, pady=1)
        tk.Button(format_body, text="Align: Left", command=lambda: set_alignment("left"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="Align: Center", command=lambda: set_alignment("center"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="Align: Right", command=lambda: set_alignment("right"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="Color: Black", command=lambda: apply_format("black_text", foreground="black"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="Color: Blue", command=lambda: apply_format("blue_text", foreground="#377dff"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(format_body, text="List Item", command=lambda: insert_text("\n- "), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)

        quick_body = section_frames["Quick Actions"]["body"]
        tk.Button(quick_body, text="Cut", command=lambda: text.event_generate("<<Cut>>"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Copy", command=lambda: text.event_generate("<<Copy>>"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Paste", command=lambda: text.event_generate("<<Paste>>"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Select Paragraph", command=lambda: text.tag_add(tk.SEL, "insert linestart", "insert lineend"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)
        tk.Button(quick_body, text="Add Page Break", command=lambda: insert_text("\n\n--- Page Break ---\n\n"), bg="#f9f9f9", relief="flat", font=("Terminal", 18)).pack(fill="x", padx=2, pady=1)

        def sync_current_page(_event=None):
            line = int(float(text.index("insert").split(".")[0]))
            page_index = min(len(page_boxes) - 1, max(0, (line - 1) // 20))
            if page_index != current_page["index"]:
                highlight_page(page_index)

        def scroll_edit_pane(event):
            delta = 0
            if hasattr(event, "delta") and event.delta:
                delta = -1 * int(event.delta / 120)
            elif getattr(event, "num", None) == 4:
                delta = -1
            elif getattr(event, "num", None) == 5:
                delta = 1
            if delta:
                edit_canvas.yview_scroll(delta, "units")

        for widget in (edit_canvas, edit_pane):
            widget.bind("<MouseWheel>", scroll_edit_pane)
            widget.bind("<Button-4>", scroll_edit_pane)
            widget.bind("<Button-5>", scroll_edit_pane)

        text.bind("<KeyRelease>", sync_current_page)
        text.bind("<ButtonRelease-1>", sync_current_page)
        text.bind("<FocusIn>", sync_current_page)

        if state["path"] is not None and state["path"].exists():
            load_file(state["path"])
        else:
            starter = "Start writing in Apple Pages.\n"
            if dark_template:
                starter = "Blank (dark) document\n\nStart writing in Apple Pages.\n"
            text.insert("1.0", starter)
        sync_current_page()

    def open_notepad(self):
        win = self.create_window("Notepad", width=470, height=330, bg="#fffde9", x=140, y=78)
        note_path = NOTES_DIR / "quick_note.txt"

        tk.Label(win.content, text="Quick Notes", bg="#fffde9", fg="black", font=("Terminal", 18, "bold")).pack(
            anchor="w",
            padx=10,
            pady=(10, 4),
        )

        text = tk.Text(win.content, wrap="word", font=("Terminal", 14), bg="#fffde9", fg="black")
        text.pack(fill="both", expand=True, padx=10, pady=8)
        if note_path.exists():
            text.insert("1.0", note_path.read_text(encoding="utf-8", errors="replace"))

        footer = tk.Frame(win.content, bg="#fffde9")
        footer.pack(fill="x", padx=10, pady=(0, 10))

        def save_note():
            note_path.write_text(text.get("1.0", tk.END), encoding="utf-8")
            messagebox.showinfo("Notepad", f"Saved to {note_path}")

        def snapshot():
            name = simpledialog.askstring("Snapshot", "Snapshot file name:")
            if not name:
                return
            target = NOTES_DIR / (name if name.endswith(".txt") else f"{name}.txt")
            target.write_text(text.get("1.0", tk.END), encoding="utf-8")
            messagebox.showinfo("Notepad", f"Saved to {target}")

        tk.Button(footer, text="SAVE QUICK NOTE", command=save_note, bg="#d8d8d8", font=("Terminal", 12)).pack(side="left")
        tk.Button(footer, text="SAVE SNAPSHOT", command=snapshot, bg="#d8d8d8", font=("Terminal", 12)).pack(
            side="left",
            padx=8,
        )

    def open_games_hub(self):
        win = self.create_window("Games", width=620, height=430, bg="#efefef", x=120, y=58)
        notebook = ttk.Notebook(win.content)
        notebook.pack(fill="both", expand=True, padx=8, pady=8)

        guess_tab = tk.Frame(notebook, bg="#f4f4f4")
        click_tab = tk.Frame(notebook, bg="#f4f4f4")
        pong_tab = tk.Frame(notebook, bg="#111111")
        notebook.add(guess_tab, text="Guess")
        notebook.add(click_tab, text="Click Rush")
        notebook.add(pong_tab, text="Pong")

        self.build_guess_game(guess_tab)
        self.build_click_rush(click_tab)
        self.build_pong(pong_tab)

    def build_guess_game(self, parent):
        target = {"value": random.randint(1, 100), "tries": 0}
        tk.Label(parent, text="Guess a number from 1 to 100", bg="#f4f4f4", font=("Terminal", 18, "bold")).pack(
            pady=(30, 12)
        )
        entry = tk.Entry(parent, font=("Terminal", 16), justify="center")
        entry.pack(pady=8)
        result = tk.Label(parent, text="Start guessing.", bg="#f4f4f4", font=("Terminal", 14))
        result.pack(pady=8)

        def submit():
            try:
                guess = int(entry.get())
            except ValueError:
                result.config(text="Enter a valid whole number.")
                return
            target["tries"] += 1
            if guess < target["value"]:
                result.config(text="Too low.")
            elif guess > target["value"]:
                result.config(text="Too high.")
            else:
                result.config(text=f"You got it in {target['tries']} tries.")

        def reset():
            target["value"] = random.randint(1, 100)
            target["tries"] = 0
            entry.delete(0, tk.END)
            result.config(text="New game started.")

        tk.Button(parent, text="GUESS", command=submit, bg="#d8d8d8", font=("Terminal", 12)).pack(pady=6)
        tk.Button(parent, text="RESET", command=reset, bg="#d8d8d8", font=("Terminal", 12)).pack()

    def build_click_rush(self, parent):
        state = {"time_left": 10, "score": 0, "running": False}
        score_label = tk.Label(parent, text="Score: 0", bg="#f4f4f4", font=("Terminal", 18, "bold"))
        score_label.pack(pady=(26, 8))
        timer_label = tk.Label(parent, text="Time: 10", bg="#f4f4f4", font=("Terminal", 16))
        timer_label.pack(pady=6)

        def tick():
            if not state["running"]:
                return
            state["time_left"] -= 1
            timer_label.config(text=f"Time: {state['time_left']}")
            if state["time_left"] <= 0:
                state["running"] = False
                messagebox.showinfo("Click Rush", f"Final score: {state['score']}")
                return
            parent.after(1000, tick)

        def start():
            state["time_left"] = 10
            state["score"] = 0
            state["running"] = True
            score_label.config(text="Score: 0")
            timer_label.config(text="Time: 10")
            tick()

        def click():
            if state["running"]:
                state["score"] += 1
                score_label.config(text=f"Score: {state['score']}")

        tk.Button(parent, text="START", command=start, bg="#d8d8d8", font=("Terminal", 12)).pack(pady=6)
        tk.Button(parent, text="CLICK ME FAST", command=click, bg="#1400ff", fg="white", font=("Terminal", 16)).pack(
            pady=28
        )

    def build_pong(self, parent):
        canvas = tk.Canvas(parent, bg="#111111", width=720, height=420, highlightthickness=0)
        canvas.pack(padx=12, pady=12)
        paddle = canvas.create_rectangle(300, 384, 420, 398, fill="#66a3ff", outline="")
        ball = canvas.create_oval(346, 210, 366, 230, fill="white", outline="")
        score_text = canvas.create_text(650, 26, text="Score: 0", fill="#a7f3d0", font=("Terminal", 16))
        canvas.create_text(120, 26, text="Mini Pong", fill="white", font=("Terminal", 18))

        state = {"dx": 4, "dy": 4, "score": 0}

        def move_paddle(event):
            x = max(60, min(event.x, 660))
            canvas.coords(paddle, x - 60, 384, x + 60, 398)

        def animate():
            bx1, by1, bx2, by2 = canvas.coords(ball)
            px1, py1, px2, py2 = canvas.coords(paddle)

            if bx1 <= 0 or bx2 >= 720:
                state["dx"] *= -1
            if by1 <= 40:
                state["dy"] *= -1
            if by2 >= py1 and px1 <= (bx1 + bx2) / 2 <= px2 and state["dy"] > 0:
                state["dy"] *= -1
                state["score"] += 1
                canvas.itemconfigure(score_text, text=f"Score: {state['score']}")
            elif by2 >= 420:
                state["score"] = 0
                state["dx"] = random.choice([-4, 4])
                state["dy"] = -4
                canvas.itemconfigure(score_text, text="Score: 0")
                canvas.coords(ball, 346, 210, 366, 230)
                parent.after(800, animate)
                return

            canvas.move(ball, state["dx"], state["dy"])
            parent.after(16, animate)

        canvas.bind("<Motion>", move_paddle)
        animate()

    def open_clock(self):
        win = self.create_window("Clock", width=340, height=280, bg="#efefef", x=190, y=96)
        digital = tk.Label(win.content, text="", bg="#efefef", fg="black", font=("Terminal", 28, "bold"))
        digital.pack(pady=(26, 6))
        date_label = tk.Label(win.content, text="", bg="#efefef", fg="black", font=("Terminal", 14))
        date_label.pack()

        face = tk.Canvas(win.content, width=240, height=210, bg="#efefef", highlightthickness=0)
        face.pack(pady=14)

        def redraw():
            now = datetime.now()
            digital.config(text=now.strftime("%H:%M:%S"))
            date_label.config(text=now.strftime("%A, %B %d, %Y"))
            face.delete("all")
            cx, cy, r = 120, 100, 74
            face.create_oval(cx - r, cy - r, cx + r, cy + r, outline="#1400ff", width=3)
            for hour in range(12):
                angle = math.radians(hour * 30 - 90)
                x1 = cx + math.cos(angle) * 60
                y1 = cy + math.sin(angle) * 60
                x2 = cx + math.cos(angle) * 72
                y2 = cy + math.sin(angle) * 72
                face.create_line(x1, y1, x2, y2, fill="black", width=2)

            second_angle = math.radians(now.second * 6 - 90)
            minute_angle = math.radians((now.minute + now.second / 60) * 6 - 90)
            hour_angle = math.radians(((now.hour % 12) + now.minute / 60) * 30 - 90)

            face.create_line(cx, cy, cx + math.cos(hour_angle) * 34, cy + math.sin(hour_angle) * 34, fill="#f59e0b", width=4)
            face.create_line(cx, cy, cx + math.cos(minute_angle) * 50, cy + math.sin(minute_angle) * 50, fill="#10b981", width=3)
            face.create_line(cx, cy, cx + math.cos(second_angle) * 58, cy + math.sin(second_angle) * 58, fill="#ef4444", width=2)
            face.create_oval(cx - 4, cy - 4, cx + 4, cy + 4, fill="black", outline="")
            if win.winfo_exists():
                win.after(1000, redraw)

        redraw()

    def open_camera(self):
        win = self.create_window("Camera", width=660, height=470, bg="#efefef", x=106, y=42)
        status = tk.Label(
            win.content,
            text="Install opencv-python and pillow for live preview and recording.",
            bg="#efefef",
            fg="black",
            font=("Terminal", 12),
        )
        status.pack(anchor="w", padx=10, pady=(10, 6))

        preview = tk.Label(win.content, bg="black", fg="white", font=("Terminal", 16), text="Camera stopped")
        preview.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        controls = tk.Frame(win.content, bg="#efefef")
        controls.pack(fill="x", padx=10, pady=(0, 10))

        state = {
            "cap": None,
            "frame": None,
            "previewing": False,
            "recording": False,
            "writer": None,
            "video_path": None,
        }

        def stop_camera():
            state["previewing"] = False
            state["recording"] = False
            if state["writer"] is not None:
                state["writer"].release()
                state["writer"] = None
            if state["cap"] is not None:
                state["cap"].release()
                state["cap"] = None
            preview.config(image="", text="Camera stopped")
            status.config(text="Camera stopped.")

        def update_frame():
            if not state["previewing"] or state["cap"] is None:
                return
            ok, frame = state["cap"].read()
            if not ok:
                status.config(text="Could not read from camera.")
                stop_camera()
                return
            state["frame"] = frame.copy()
            if state["recording"] and state["writer"] is not None:
                state["writer"].write(frame)

            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = Image.fromarray(image)
            image.thumbnail((820, 420))
            tk_image = ImageTk.PhotoImage(image=image)
            preview.image = tk_image
            preview.config(image=tk_image, text="")
            if win.winfo_exists():
                win.after(30, update_frame)

        def start_camera():
            if cv2 is None or Image is None or ImageTk is None:
                preview.config(text="Missing dependencies:\npip install opencv-python pillow", image="")
                status.config(text="Camera preview unavailable.")
                return
            if state["previewing"]:
                return
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                status.config(text="No camera found or access was denied.")
                preview.config(text="Camera unavailable", image="")
                return
            state["cap"] = cap
            state["previewing"] = True
            status.config(text="Live preview running.")
            update_frame()

        def take_photo():
            if state["frame"] is None:
                status.config(text="Start the camera before taking a photo.")
                return
            photo_path = PHOTOS_DIR / f"photo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            cv2.imwrite(str(photo_path), state["frame"])
            status.config(text=f"Saved photo to {photo_path.name}")

        def toggle_record():
            if state["cap"] is None or state["frame"] is None:
                status.config(text="Start the camera before recording.")
                return
            if not state["recording"]:
                video_path = VIDEOS_DIR / f"video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"
                fourcc = cv2.VideoWriter_fourcc(*"XVID")
                height, width = state["frame"].shape[:2]
                state["writer"] = cv2.VideoWriter(str(video_path), fourcc, 20.0, (width, height))
                state["video_path"] = video_path
                state["recording"] = True
                status.config(text=f"Recording to {video_path.name}")
            else:
                state["recording"] = False
                if state["writer"] is not None:
                    state["writer"].release()
                    state["writer"] = None
                if state["video_path"] is not None:
                    status.config(text=f"Saved video to {state['video_path'].name}")

        for label, callback in (
            ("START CAMERA", start_camera),
            ("TAKE PHOTO", take_photo),
            ("START / STOP RECORD", toggle_record),
            ("STOP CAMERA", stop_camera),
        ):
            tk.Button(controls, text=label, command=callback, bg="#d8d8d8", font=("Terminal", 12)).pack(
                side="left",
                padx=4,
            )

        win.on_close_callback = stop_camera

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    VirtualOS().run()
