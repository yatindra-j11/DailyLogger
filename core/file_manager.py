import os
import shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "DailyLogs")

os.makedirs(DATA_DIR, exist_ok=True)


def get_day_path(date_str):
    y, m, d = date_str.split("-")
    return os.path.join(DATA_DIR, y, m, d)


def ensure_day(date_str):
    path = get_day_path(date_str)
    files_path = os.path.join(path, "files")

    os.makedirs(files_path, exist_ok=True)

    note_path = os.path.join(path, "note.md")
    if not os.path.exists(note_path):
        with open(note_path, "w") as f:
            f.write("")

    return path


def read_note(date_str):
    note_path = os.path.join(get_day_path(date_str), "note.md")
    if os.path.exists(note_path):
        with open(note_path, "r") as f:
            return f.read()
    return ""


def save_note(date_str, content):
    ensure_day(date_str)
    note_path = os.path.join(get_day_path(date_str), "note.md")
    with open(note_path, "w") as f:
        f.write(content)


def get_files(date_str):
    path = os.path.join(get_day_path(date_str), "files")
    if os.path.exists(path):
        return os.listdir(path)
    return []


def delete_file(date_str, filename):
    path = os.path.join(get_day_path(date_str), "files", filename)
    if os.path.exists(path):
        os.remove(path)


def delete_day(date_str):
    path = get_day_path(date_str)
    if os.path.exists(path):
        shutil.rmtree(path)