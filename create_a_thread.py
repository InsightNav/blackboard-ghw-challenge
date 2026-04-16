import asyncio
import os
from backboard import BackboardClient
import dotenv

dotenv.load_dotenv()
ASSISTANT_ID = "your_assistant_id"

async def main():
    client = BackboardClient(api_key=os.getenv("API_KEY"))

    thread = await client.create_thread(ASSISTANT_ID)
    print(f"Created thread: {thread.thread_id}")

asyncio.run(main())