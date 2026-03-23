from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.core.database import engine, get_db
from app.models.pokemon import Base
from app.api.pokemon import router as pokemon_router
from app.services.data_loader import run_pokedex_setup
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pokedex TPCI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite que cualquier frontend se conecte (ideal para local)
    allow_credentials=True,
    allow_methods=["*"],  # Permite GET, POST, PUT, DELETE...
    allow_headers=["*"],
)

app.include_router(pokemon_router)

@app.post("/setup/init")
async def initialize_pokedex(db: Session = Depends(get_db)):
    await run_pokedex_setup(db, limit=1025) 
    return {"message": "Carga masiva completada"}

@app.get("/")
async def root():
    return {"message": "API Pokedex TPCI - Fase 1 Lista"}