import asyncio
import logging


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def fetch_data():
    logger.info("Starting to fetch data...")
    await asyncio.sleep(2)  # Simulate a network operation
    logger.info("Data fetched successfully.")
    return {"data": "Sample data"}

async def process_data(data):
    logger.info("Starting to process data...")
    await asyncio.sleep(1)  # Simulate data processing
    processed_data = data["data"].upper()
    logger.info("Data processed successfully.")
    return processed_data

async def main():
    data = await fetch_data()
    processed_data = await process_data(data)
    logger.info(f"Processed Data: {processed_data}")

if __name__ == "__main__":
    asyncio.run(main())