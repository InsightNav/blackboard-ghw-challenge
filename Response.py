import asyncio
import os
from backboard import BackboardClient
import dotenv

dotenv.load_dotenv()

async def main():
    client = BackboardClient(api_key=os.getenv("API_KEY"))

    response = await client.add_message(
        thread_id="53968765-ff3d-4999-b52f-a8e0683ad87f",
        content="say Hello World",
        stream=False,
    )
    print(f"Assistant: {response.messages[0]['content']}")

asyncio.run(main())