from sqlalchemy import Column, Integer, String, JSON
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

class Pokemon(Base):
    __tablename__ = "pokemons"

    id = Column(Integer, primary_key=True, index=True)  
    nombre = Column(String, nullable=False)             
    tipo1 = Column(String, nullable=False)              
    tipo2 = Column(String, nullable=True)               
    stats = Column(JSON, nullable=False)               # PS, ATK, etc...
    sprite = Column(String, nullable=True)             # URL de la imagen 
    desc = Column(String, nullable=True)               # Descripción detallada