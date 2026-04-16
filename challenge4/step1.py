import os
import dotenv
import requests


dotenv.load_dotenv()

thread_id = "your_thread_id"

response = requests.post(
    f"https://app.backboard.io/api/threads/{thread_id}/messages",
    headers={"X-API-Key": os.getenv("API_KEY")},
    json={
        "content": "What are the latest developments in AI?",
        "web_search": "auto" # Enable web search
    }
)
result = response.json()
print(f"Assistant: {result['content']}")