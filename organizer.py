from pathlib import Path
import shutil

#Указываю путь к папке, у меня это папка Загрузки
source_dir = Path(r"C:\Users\Alhor\Downloads\TestSort")# добавил r перед строкой это = raw st
#Указываю путь к новой папке
# Словарь категорий и расширений
CATEGORIES = {
    "Изображения": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Документы": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Архивы": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Видео": [".mp4", ".avi", ".mkv", ".mov"],
    "Музыка": [".mp3", ".wav", ".flac", ".ogg"],
    "Программы": [".exe", ".msi"],
}

def organize_folder(folder_path: Path): #исправил двоеточие
    #Проверяем наличие папки
    if not folder_path.exists():
        print ("Указаная папка не найдена.")
        return

    #Перебираем все элементы в папке
    for item in folder_path.iterdir():
        #Пропускаем папки работа только с файлами
        if item.is_dir():
           continue
           
        #Получаем расширения фалов в нижнем ригистре(пример jpg.)
        file_ext = item.suffix.lower()
        moved = False

        #Ищу подходящую категорию
        for category, extensions in CATEGORIES.items():
            if file_ext in extensions:
                dest_folder = folder_path / category
                #Создаю папку категории, если ее нет
                dest_folder.mkdir(exist_ok=True)
                #Перемещаю файлы в папку
                shutil.move(str(item), str(dest_folder / item.name))
                print(f"Перемещен: {item.name} -> {category}")
                moved = True
                break
        # Если расширение не подошло нии под одну категорию , перемещаем в "Разное"
        if not moved:
            other_folder = folder_path / "Разное"
            other_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(other_folder / item.name))
            print(f"Перемещен: {item.name} -> Разное")

if __name__ == "__main__":
    organize_folder(source_dir)
    print("Сортировка завершена!")