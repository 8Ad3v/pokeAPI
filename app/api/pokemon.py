from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.pokemon import Pokemon
from app.schemas.pokemon import PokemonBase, PokemonFullDetail

router = APIRouter(prefix="/pokemons", tags=["Pokemons"])

# 1. Listado general: Retorna solo campos básicos 
@router.get("/base", response_model=List[PokemonBase])
def get_all_pokemons(db: Session = Depends(get_db)):
    return db.query(Pokemon).order_by(Pokemon.id).all()

# 2. Detalle completo: Retorna campos básicos + stats 
@router.get("/{id}/info", response_model=PokemonFullDetail)
def get_pokemon_detail(id: int, db: Session = Depends(get_db)):
    pokemon = db.query(Pokemon).filter(Pokemon.id == id).first()
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokemon no encontrado")
    return pokemon