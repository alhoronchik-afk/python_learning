from fastapi import FastAPI
from pydantic import BaseModel
from organizer import organize_folder
from pathlib import Path

# 🛡 Разрешённые папки (whitelist)
ALLOWED_ROOTS = [
    Path(r"C:\Users\Alhor\Downloads"),
    Path(r"C:\Users\Alhor\OneDrive\Desktop"),
]

def is_path_allowed(folder: Path) -> bool:
    """Проверяет, что путь внутри разрешённой папки"""
    try:
        resolved = folder.resolve()
    except (OSError, ValueError):
        return False
    return any(
        str(resolved).startswith(str(root.resolve()))
        for root in ALLOWED_ROOTS
    )
app = FastAPI(title="Organizer API", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Привет, Павел! Твой первый API работает!"}

@app.get("/hello/{name}")
def hello_name(name: str):
    return {"message": f"Привет, {name}!"}

class SortRequest(BaseModel):
    path: str

@app.post("/sort")
def sort_files(request: SortRequest):
    folder = Path(request.path)
    
    # 🔒 Проверка whitelist
    if not is_path_allowed(folder):
        return {
            "status": "error",
            "message": f"Сортировка запрещена: {request.path}"
        }
    
    if not folder.exists():
        return {"status": "error", "message": f"Папка не найдена: {request.path}"}
    
    organize_folder(folder)
    return {"status": "ok", "message": f"Сортировка завершена: {request.path}"}