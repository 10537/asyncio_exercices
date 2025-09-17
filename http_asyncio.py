import asyncio
import aiohttp
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

async def fetch_url(url):
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return data
                else:
                    logger.error(f"Failed to fetch {url}: Status {response.status}")
                    return None
        except Exception as e:
            logger.error(f"Exception occurred while fetching {url}: {e}")
            return None

async def get_pokemon_data(pokemon_id):
    url = f"{BASE_URL}{pokemon_id}/"
    data = await fetch_url(url)
    if data:
        name = data.get("name", "Unknown")
        height = data.get("height", "Unknown")
        weight = data.get("weight", "Unknown")
        logger.info(f"Pokemon ID: {pokemon_id}, Name: {name}, Height: {height}, Weight: {weight}")
        return {"id": pokemon_id, "name": name, "height": height, "weight": weight}
    return None

async def main():
    tasks = [get_pokemon_data(i) for i in range(1, 6)]
    results = await asyncio.gather(*tasks)
    for result in results:
        if result:
            logger.info(f"Fetched Data: {result}")
    logger.info("All Pokémon data fetched.")

if __name__ == "__main__":
    asyncio.run(main())