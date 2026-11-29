from fastapi import FastAPI
from pydantic import BaseModel
from organizer import organize_folder
from pathlib import Path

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
    if not folder.exists():
        return {"status": "error", "message": f"Папка не найдена: {request.path}"}
    organize_folder(folder)
    return {"status": "ok", "message": f"Сортировка завершена: {request.path}"}