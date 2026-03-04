from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.core.database import engine, get_db
from app.models.pokemon import Base
from app.api.pokemon import router as pokemon_router
from app.services.data_loader import run_pokedex_setup

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pokedex TPCI API")

app.include_router(pokemon_router)

@app.post("/setup/init")
async def initialize_pokedex(db: Session = Depends(get_db)):
    # Cargamos hasta el ID 1025 (total aproximado en marzo de 2026) 
    await run_pokedex_setup(db, limit=1025) 
    return {"message": "Carga masiva completada"}

@app.get("/")
async def root():
    return {"message": "API Pokedex TPCI - Fase 1 Lista"}