import httpx
from sqlalchemy.orm import Session
from app.models.pokemon import Pokemon
from app.services.r2_service import upload_image_to_r2

async def run_pokedex_setup(db: Session, limit: int = 151):
    async with httpx.AsyncClient() as client:
        for poke_id in range(1, limit + 1):
            # 1. Extraer datos oficiales
            resp = await client.get(f"https://pokeapi.co/api/v2/pokemon/{poke_id}")
            data = resp.json()
            
            # Extraer descripción oficial en español [cite: 12]
            spec_resp = await client.get(f"https://pokeapi.co/api/v2/pokemon-species/{poke_id}")
            description = next((e["flavor_text"] for e in spec_resp.json()["flavor_text_entries"] if e["language"]["name"] == "es"), "Sin descripción")

            # 2. Procesar Imagen (R2)
            img_url = data["sprites"]["other"]["official-artwork"]["front_default"]
            img_resp = await client.get(img_url)
            # Guardamos la imagen en tu nube con un nombre único
            r2_url = upload_image_to_r2(img_resp.content, f"pokemon_{poke_id}.png")

            # 3. Mapeo a tu esquema técnico [cite: 12]
            new_pokemon = Pokemon(
                id=data["id"],
                nombre=data["name"].upper(),
                tipo1=data["types"][0]["type"]["name"],
                tipo2=data["types"][1]["type"]["name"] if len(data["types"]) > 1 else None,
                stats={
                    "PS": data["stats"][0]["base_stat"],
                    "ATK": data["stats"][1]["base_stat"],
                    "DEF": data["stats"][2]["base_stat"],
                    "SPATK": data["stats"][3]["base_stat"],
                    "SPDEF": data["stats"][4]["base_stat"],
                    "VEL": data["stats"][5]["base_stat"]
                },
                sprite=r2_url, # Tu URL de Cloudflare R2 [cite: 12]
                desc=description.replace("\n", " ")
            )

            db.merge(new_pokemon)
            print(f"Cargado: {new_pokemon.nombre} -> {r2_url}")
        
        db.commit()