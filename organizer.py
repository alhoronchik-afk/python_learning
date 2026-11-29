from pathlib import Path
import shutil
from datetime import datetime
import argparse


CATEGORIES = {
    "Изображения": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp.",".bmp",".tiff",".tif",".ico"],
    "Документы": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Архивы": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Видео": [".mp4", ".avi", ".mkv", ".mov"],
    "Музыка": [".mp3", ".wav", ".flac", ".ogg"],
    "Программы": [".exe", ".msi"],
}

def log_action(message: str, log_file_path: Path):
    """Запись сообщения в файл лога и дублирования его в консоль"""
    print(message)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")

def get_category(file_ext: str) -> str:
    """Возвращает название категории по расширению файла"""
    for category, extensions in CATEGORIES.items():
        if file_ext in extensions:
            return category
    return "Разное"

def organize_folder(folder_path: Path):
    if not folder_path.exists():
        print("Указанная папка не найдена.")
        return

    log_file = folder_path / "organizer_log.txt"
    log_action(f"🚀 Начало сортировки папки: {folder_path}", log_file)

    for item in folder_path.iterdir():
        if item.is_dir():
            continue
        if item.name == log_file.name:
            continue
        if item.name.startswith("~$"):
            continue

        file_ext = item.suffix.lower()
        category = get_category(file_ext)  # ← Вызываем функцию
        dest_folder = folder_path / category
        dest_folder.mkdir(exist_ok=True)

        try:
            shutil.move(str(item), str(dest_folder / item.name))
            log_action(f"✅ Успешно: '{item.name}' -> {category}", log_file)
        except PermissionError:
            log_action(f"⚠️ Ошибка доступа (файл занят или нет прав): '{item.name}'", log_file)
        except Exception as e:
            log_action(f"❌ Неизвестная ошибка с файлом '{item.name}': {e}", log_file)

    log_action("🏁 Сортировка завершена!", log_file)

if __name__ == "__main__":
    #Создаю парсер аргумент
    parser= argparse.ArgumentParser(description="Скрипт для сортировки файлов по категориям")

    #Добовляю аргумент --path
    parser.add_argument("--path", type=str, required=True, help="Путь к папке для сортировки")

    #Читаем аргумент терминала
    args = parser.parse_args()

    # Передаем путь к функиции
    source_dir = Path(args.path)
    organize_folder(source_dir)