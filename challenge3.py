import asyncio
import os
from backboard import BackboardClient
import dotenv

dotenv.load_dotenv()

ASSISTANT_ID = os.getenv("ASSISTANT_ID")

async def main():
    client = BackboardClient(api_key=os.getenv("API_KEY"))

    document = await client.upload_document_to_assistant(
            ASSISTANT_ID,
            "data.pdf"
    )

    print("Waiting for document to be indexed...")

    while True:
        status = await client.get_document_status(document.document_id)
        if status.status == "indexed":
            print("Document indexed successfully!")
            break
        elif status.status == "failed":
            print(f"Document indexing failed: {status.status_message}")
            return

        await asyncio.sleep(2)

    thread = await client.create_thread(ASSISTANT_ID)

    async for chunk in await client.add_message(
        thread_id=thread.thread_id,
        content="What are the key points in the uploaded document?",
        stream=True
    ):

        if chunk.get("type") == "content_streaming":
            c = chunk.get("content", "")
            if c:
                print(c, end="", flush=True)

    print()
if __name__ == "__main__":
    asyncio.run(main())