from pydantic import BaseModel
from typing import Optional, Dict

# Esquema para GET/pokemons/base (Solo campos básicos) 
class PokemonBase(BaseModel):
    id: int
    nombre: str
    tipo1: str
    tipo2: Optional[str] = None
    sprite: Optional[str] = None
    desc: Optional[str] = None

    class Config:
        from_attributes = True

# Esquema para GET/pokemon/{id}/info (Campos básicos + STATS) 
class PokemonFullDetail(PokemonBase):
    stats: Dict[str, int] # Aquí viajan PS, ATK, SPATK, DEF, SPDEF, VEL [cite: 12]