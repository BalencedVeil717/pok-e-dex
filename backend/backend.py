from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()


@app.get("/")
async def root():
    return {"status": "Alive!"}


@app.get("/pokemon/{pokemon_id}")
def get_pokemon(pokemon_id: int):
    url = f'https://pokeapi.co/api/v2/pokemon/{pokemon_id}'
    try:
        with httpx.Client() as client:
            response = client.get(url)
            response.raise_for_status()
            if response.status_code == 200:
                pokemon = response.json()
                print(type(pokemon))
    except HTTPException as err:
        print(err)

    return pokemon
