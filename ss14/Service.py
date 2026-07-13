from fastapi import HTTPException
from sqlalchemy import func
from models import Game
def get_games_service(db):
    return db.query(Game).all()
def get_game_service(db, game_id):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy game"
        )
    return game
def add_game_service(db, game):
    new_game = Game(
        game_name=game.game_name,
        developer=game.developer,
        genre=game.genre,
        price=game.price,
        release_year=game.release_year
    )
    db.add(new_game)
    db.commit()
    db.refresh(new_game)
    return new_game
def update_game_service(db, game_id, ugame):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy game"
        )
    game.game_name = ugame.game_name
    game.developer = ugame.developer
    game.genre = ugame.genre
    game.price = ugame.price
    game.release_year = ugame.release_year
    db.commit()
    db.refresh(game)
    return game
def delete_game_service(db, game_id):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy game"
        )
    db.delete(game)
    db.commit()
    return game
def search_game_service(db, genre):
    return db.query(Game).filter(Game.genre.like(f"%{genre}%")).all()
def filter_game_service(db, developer):
    return db.query(Game).filter(Game.developer.ilike(f"%{developer}%")).all()
def sort_game_service(db, field="price", order="desc"):
    if field == "release_year":
        if order == "asc":
            return db.query(Game).order_by(Game.release_year.asc()).all()
        return db.query(Game).order_by(Game.release_year.desc()).all()
    else:
        if order == "asc":
            return db.query(Game).order_by(Game.price.asc()).all()
        return db.query(Game).order_by(Game.price.desc()).all()
def stats_game_service(db):
    return db.query(
        Game.genre,
        func.count(Game.id)
    ).group_by(
        Game.genre
    ).all()