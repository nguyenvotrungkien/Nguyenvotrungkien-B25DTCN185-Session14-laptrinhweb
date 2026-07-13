from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import sessionlocal
from schemas import GameCreate
from Service import *
app = FastAPI()
@app.get("/")
def home():
    return {
        "message": "API đang chạy"
    }
def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()
@app.get("/games")
def get_games(db: Session = Depends(get_db)):
    service = get_games_service(db)
    return {
        "message": "Lấy danh sách game thành công",
        "data": service
    }
@app.get("/games/{game_id}")
def get_game(game_id: int, db: Session = Depends(get_db)):
    service = get_game_service(db, game_id)
    return {
        "message": "Lấy chi tiết game thành công",
        "data": service
    }
@app.post("/games")
def add_game(game: GameCreate, db: Session = Depends(get_db)):
    service = add_game_service(db, game)
    return {
        "message": "Thêm game thành công",
        "data": service
    }
@app.put("/games/{game_id}")
def update_game(game_id: int, game: GameCreate, db: Session = Depends(get_db)):
    service = update_game_service(db, game_id, game)
    return {
        "message": "Cập nhật game thành công",
        "data": service
    }
@app.delete("/games/{game_id}")
def delete_game(game_id: int, db: Session = Depends(get_db)):
    service = delete_game_service(db, game_id)
    return {
        "message": "Xóa game thành công",
        "data": service.delete_game_service(db, game_id)
    }
@app.get("/games/search")
def search_game(genre: str, db: Session = Depends(get_db)):
    service = search_game_service(db, genre)
    return {
        "message": "Tìm kiếm thành công",
        "data": service
    }
@app.get("/games/filter")
def filter_game(developer: str, db: Session = Depends(get_db)):
    service = filter_game_service(db, developer)
    return {
        "message": "Lọc thành công",
        "data": service
    }
@app.get("/games/sort")
def sort_game(
    field: str = "price",
    order: str = "desc",
    db: Session = Depends(get_db)
):
    service = sort_game_service(db, field, order)
    return {
        "message": "Sắp xếp thành công",
        "data": service
    }
@app.get("/games/stats")
def stats_game(db: Session = Depends(get_db)):
    service = stats_game_service(db)
    return {
        "message": "Thống kê thành công",
        "data": service
    }