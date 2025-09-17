import asyncio
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def taskOperation(task_id):
    logger.info(f"Task {task_id}: Starting operation...")
    await asyncio.sleep(2)  # Simulate a network operation
    logger.info(f"Task {task_id}: Operation completed.")
    return f"Result from task {task_id}"

async def main():
    tasks = [taskOperation(i) for i in range(5)]  # Create multiple tasks
    results = await asyncio.gather(*tasks)  # Run tasks concurrently
    for result in results:
        logger.info(result)
    logger.info("All tasks completed.")

if __name__ == "__main__":
    asyncio.run(main())