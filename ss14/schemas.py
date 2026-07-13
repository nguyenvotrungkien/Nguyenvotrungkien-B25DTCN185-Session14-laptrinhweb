from pydantic import BaseModel
class GameCreate(BaseModel):
    game_name: str
    developer: str
    genre: str
    price: float
    release_year: int