import asyncio
import logging
import random

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def get_tickets():
    logger.info("Fetching tickets...")
    await asyncio.sleep(2)  # Simulate a network operation
    tickets = ["Ticket1", "Ticket2", "Ticket3"]
    logger.info("Tickets fetched successfully.")
    return tickets

async def process_tickets(ticket):
    logger.info("Processing tickets...")
    await asyncio.sleep(random.uniform(0.5, 2.0))  # Simulate processing time
    result = ticket.upper()
    logger.info("Tickets processed successfully.")
    return result

async def main():
    tickets = await get_tickets()
    tasks = [asyncio.create_task(process_tickets(ticket)) for ticket in tickets]
    tickets_result = await asyncio.gather(*tasks)
    for pt in tickets_result:
        logger.info(f"Processed Ticket: {pt}")
    logger.info("All tickets processed.")

if __name__ == "__main__":
    asyncio.run(main())